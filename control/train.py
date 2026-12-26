"""LQR + Q-learning for the Echo Balancer (simulation). Writes Balance/gains.h
Run:  python train.py --episodes 1500        Needs numpy and scipy."""
import argparse, math
import numpy as np
from scipy.linalg import expm, solve_discrete_are

G, L, A_COM = 9.81, 0.172, 0.089      # gravity, wheelbase, COM ahead of rear axle (m)
H = 0.071                             # COM height (m), CAD estimate
TAU = 0.05                            # front motor time constant (s): GUESS, measure it
VMAX = 0.90                           # m/s at full PWM (300 RPM, 59 mm): GUESS
DT, ALPHA = 0.005, 0.998              # 200 Hz loop, complementary filter weight
RL_EVERY = 20                         # agent picks a gain set every 0.1 s
# (Q diagonal for [tilt, tilt rate, wheel position, wheel speed], R)
DESIGNS = [([20, 1, 2.0, 0.1], 4.0),  # K0 soft
           ([60, 2, 4.0, 0.1], 1.0),  # K1 normal
           ([200, 4, 6.0, 0.1], 0.3)] # K2 stiff

def design(q, r):
    """State [theta, theta_dot, x_wheel, v_wheel], input = commanded wheel speed."""
    k = A_COM / L                     # support line under COM moves k * wheel motion
    A = np.array([[0, 1, 0, 0],
                  [G/H, 0, 0, k/(H*TAU)],
                  [0, 0, 0, 1],
                  [0, 0, 0, -1/TAU]], float)
    B = np.array([[0], [-k/(H*TAU)], [0], [1/TAU]], float)
    M = expm(np.block([[A, B], [np.zeros((1, 5))]]) * DT)
    Ad, Bd, R = M[:4, :4], M[:4, 4:], np.array([[r]])
    P = solve_discrete_are(Ad, Bd, np.diag(q), R)
    return np.linalg.solve(R + Bd.T @ P @ Bd, Bd.T @ P @ Ad)[0]

K = np.array([design(q, r) for q, r in DESIGNS])

def state_index(theta, rate, speed, active):
    mag = 0 if abs(theta) < 0.017 else 1 if abs(theta) < 0.052 else 2      # 1 deg, 3 deg
    trend = 1 if abs(rate) < 0.1 else (2 if theta * rate > 0 else 0)
    nav = 0 if speed < 0.05 else 1 if speed < 0.25 else 2
    return ((mag * 3 + trend) * 3 + nav) * 3 + active

def scenario(rng):
    return dict(h=H*rng.uniform(0.85, 1.25), tau=TAU*rng.uniform(0.7, 1.5),
                vmax=VMAX*rng.uniform(0.85, 1.1), dead=rng.uniform(0, 0.02),
                trim=math.radians(rng.uniform(-0.4, 0.4)), bias=rng.uniform(-0.005, 0.005),
                fwd=0.0,
                th0=math.radians(rng.uniform(-8, 8)),
                kicks={int(t/DT): rng.uniform(-1.0, 1.0) for t in (1.5, 3.5)})

def run(sc, policy, rng, seconds=5.0, learn=None):
    """policy: int (fixed gain) or Q array. Returns (fell, rms_deg, peak_deg)."""
    th, w, x, v = sc["th0"], 0.0, 0.0, 0.0
    est, active, prev, reward, cost = th, 1, None, 0.0, []
    k = A_COM / L
    for i in range(int(seconds / DT)):
        if i % RL_EVERY == 0 and not isinstance(policy, int):
            s = state_index(est, rate_m if i else 0.0, sc["fwd"], active)
            if learn is not None and prev is not None:
                policy[prev] += learn["lr"] * (reward + 0.95*policy[s].max() - policy[prev])
            if learn is not None and rng.random() < learn["eps"]:
                active = int(rng.integers(3))
            else:   # keep K1 unless another is strictly better
                active = 1 if policy[s, 1] >= policy[s].max() else int(policy[s].argmax())
            prev, reward = (s, active), 0.0
        rate_m = w + sc["bias"] + rng.normal(0, 0.01)
        cmd = float(np.clip(-K[active if not isinstance(policy, int) else policy]
                            @ [est, rate_m, x, v], -VMAX, VMAX))
        real = max(-VMAX*90/205,min(VMAX*90/205,cmd)) * sc["vmax"] / VMAX
        if abs(real) < sc["dead"]:
            real = 0.0
        vdot = (real - v) / sc["tau"]
        a = k*vdot + sc["fwd"]*v/L          # includes the turning (centrifugal) term
        wdot = (G*math.sin(th - sc["trim"]) - a*math.cos(th)) / sc["h"]
        if i in sc["kicks"]:
            w += sc["kicks"][i]
        w += wdot*DT; th += w*DT; v += vdot*DT; x += v*DT
        # IMU at 0.09 m: accelerometer also feels the bike's own motion
        fl = a*math.cos(th) + 0.09*wdot - G*math.sin(th)
        fu = a*math.sin(th) - 0.09*w*w + G*math.cos(th)
        acc = math.atan2(-fl, fu) + rng.normal(0, 0.02)
        est = ALPHA*(est + rate_m*DT) + (1-ALPHA)*acc
        cost.append(th*th)
        reward -= (25*th*th + 0.02*cmd*cmd) / RL_EVERY * 10
        if abs(th) > math.radians(15):
            if learn is not None and prev is not None:
                policy[prev] += learn["lr"] * (-50 - policy[prev])
            return True, 15.0, 15.0
    c = np.array(cost)
    return False, math.degrees(math.sqrt(c.mean())), math.degrees(math.sqrt(c.max()))

def evaluate(policy, n=200):
    res = [run(scenario(np.random.default_rng(10_000+j)), policy,
               np.random.default_rng(20_000+j)) for j in range(n)]
    ok = [r for r in res if not r[0]]
    return (n-len(ok), np.mean([r[1] for r in ok]) if ok else float("nan"),
            np.mean([r[2] for r in ok]) if ok else float("nan"))

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--episodes", type=int, default=1500)
    args = ap.parse_args()
    rng = np.random.default_rng(1)
    Q = np.zeros((81, 3))
    for ep in range(args.episodes):
        frac = ep / args.episodes
        run(scenario(rng), Q, rng, learn={"lr": 0.15*(1-frac)+0.02, "eps": 0.3*(1-frac)+0.02})
    scale = 127.0 / max(np.abs(Q).max(), 1e-9)
    Q8 = np.round(Q*scale).astype(np.int8)
    print(f"{'controller':22s}{'falls/200':>10s}{'RMS deg':>10s}{'peak deg':>10s}")
    for name, p in [("LQR K0 soft", 0), ("LQR K1 normal", 1), ("LQR K2 stiff", 2),
                    ("RL picks K (float)", Q), ("RL picks K (int8)", Q8.astype(float))]:
        f, rms, peak = evaluate(p)
        print(f"{name:22s}{f:10d}{rms:10.2f}{peak:10.2f}")
    for folder in ("Balance",):
        with open(folder + "/gains.h", "w") as fh:
            fh.write("// Generated by train.py from a SIMULATION. Not tuned on hardware.\n#pragma once\n")
            fh.write(f"const float Q_SCALE = {scale:.5f}f;\n")
            fh.write("#include <avr/pgmspace.h>\n// columns: tilt(rad), rate(rad/s), wheel pos(m), wheel speed(m/s)\n")
            fh.write("const float K[3][4] = {\n" + "".join(
                "  {" + ", ".join(f"{g:.4f}f" for g in row) + "},\n" for row in K) + "};\n")
            fh.write("const int8_t QTABLE[81][3] PROGMEM = {\n" + "".join(
                "  {%d, %d, %d},\n" % tuple(row) for row in Q8) + "};\n")
    print(K)

if __name__ == "__main__":
    main()
