# EB01 | Nano wiring and first balance tests

Open **Balance/Balance.ino** with gains.h in the same folder. This is a stationary test build. Rear drive stays off. No wall following or Hall navigation. No controller has been tested on this physical bike.

## Check the PCB first

This is the logical map inherited from the supplied balance_rl code. Verify each signal, jumper and connector orientation against your exact Task 4B board before applying motor power. Use the kit sockets and driver. Never wire motors or the LiPo directly to Nano pins.

| Device | Nano signals assumed |
|---|---|
| GY-87 MPU at 0x68 | SDA A4, SCL A5, common GND, supply via designated kit header |
| Front encoder | A D2 rising edge, B D3 direction, use encoder harness |
| Front driver | enable PWM D6, directions A2 and A3 |
| Rear driver | enable D5, directions D4 and D9, held off in stages 1 and 2 |
| Ultrasound front / left / right | trigger and echo D10/D11, D12/D13, D7/D8 respectively, unused here |
| Hall sensors | pins unverified, unused here |
| USB serial | keep D0 and D1 clear |

## Calibration

1. Disconnect motor power. Secure the motor mounts, battery and IMU. Keep wires clear of the tyre and sensor faces. The GY-87 must be rigid, Z up, X along the bike. If Y runs along the bike set SWAP_XY true. A vertical or dangling module needs remounting before use.
2. In Arduino IDE select Arduino AVR Boards > Arduino Nano, ATmega328P and the USB port. Try Old Bootloader if uploading fails. Leave STAGE at 0. Upload. Open Serial Monitor at 115200 baud. Hold upright and still for about three seconds on each reset, including when opening Serial Monitor. Wait for Ready. A fault requires a reset after checking motion, I2C address, wiring and orientation.
3. Send t to toggle CSV readings. Columns are roll error in degrees, roll rate in degrees/s, cumulative encoder count, gain index, signed balance PWM and still flag. The PWM column excludes test pulses. With both wheels on a flat surface hold the frame upright sideways. A front-to-back slope is separate. When the last column is 1 send z. Wait for confirmation. Repeat after every reset. If ignored, check stillness and that raw roll is within 15 degrees.
4. Lean towards the BO motor housing. Roll must increase and rate must be positive while moving that way. If both are backwards flip IMU_SIGN. If pitch dominates, check SWAP_XY. If angle and rate disagree stop and check axis alignment.
5. With motor power isolated and encoder logic powered, mark the omni hub. Turn the hub slowly through three full turns, not the little rollers. Divide the absolute count change by three. Repeat in reverse. Enter the result in COUNTS_PER_REV. Verify the actual omni diameter in WHEEL_M. Do not force a resistant gearbox.
6. Only after checking the pinout, set STAGE to 1 and upload with motor power disconnected. Secure the bike with the wheel clear. Use the approved kit power arrangement and keep a physical power cutoff within reach. Send t then m once when still. The 120 ms pulse should move the bottom tread away from the BO housing side so the chassis would move toward that side. Reverse MOTOR_SIGN if needed. Once direction is correct, the count must increase. Otherwise flip ENC_SIGN. Repeat after edits. If no motion, check driver power and jumpers. Never arm with missing counts. TEST_PWM can be adjusted between trials to find the lowest repeatable starting PWM. Set DEADBAND accordingly. This unloaded estimate may change under load.

## Supported trials

7. Disconnect power before adjustments. Set STAGE to 2, keep RL_DEFAULT false, upload and repeat zeroing. Use a loose catch harness that allows lateral motion and prevents a fall. Keep the switch accessible. Send t then a when upright within 3 degrees and still for one second. Commands are single lowercase letters. The front wheel should roll under a lean. Send x to stop. Cut motor power immediately on runaway, binding or unexpected direction. USB is not a safety interlock.
8. Each trial ends after 3 seconds or earlier on excessive tilt, rate, travel, sustained saturation or possible stall. A timing or IMU fault latches off. Never release an unstable bike. Check signs, counts, mount rigidity and zero before changing gains. Increase RUN_MS gradually only after repeated stable supported tests.
9. While stopped send r to toggle between K1 and RL. Repeat identical trials with a, recording angle, peak error and early stops. RL selects among three LQR gains every 100 ms, falling back to K1 at 5 degrees. There is no random exploration on the robot. Keep fixed gains if they work better. No automatic restart after a fall.
10. To retrain, install numpy and scipy and run python train.py --episodes 1500 from control. Back up gains.h first. Update L (wheelbase), A_COM (wheelbase times front load divided by total load with both supports level), H (independently measured CG height), TAU and VMAX in SI units. Match VMAX in the sketch. The simulated 90/205 speed fraction assumes PWM_LIMIT 140 and DEADBAND 50. Recalculate as (limit minus deadband)/(255 minus deadband) if changed. Recompile and repeat checks.

The included simulation uses estimates and ideal velocity feedback. It omits firmware filtering of encoder speed, the 5 degree fallback and several stops. Its 200 trials per policy are a comparison only. RMS and peak averages exclude falls. The soft fixed gain had fewer simulated falls than RL. Physical stability remains unknown.
