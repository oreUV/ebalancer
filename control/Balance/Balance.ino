// EB01 stationary balance test, based on supplied balance_rl.
// 0 sensors only, 1 pulse test, 2 supported balance trials
const int STAGE = 0;
const bool RL_DEFAULT = false;
const int PWM_LIMIT = 140;
const int TEST_PWM = 80;
const unsigned long RUN_MS = 3000;
const bool SWAP_XY = false; // Z up, X longitudinal by default
#include <Wire.h>

#include "gains.h"

// ---- Pins from the Task 4B table ----
const uint8_t REAR_EN = 5, REAR_IN1 = 4, REAR_IN2 = 9;
const uint8_t FRONT_EN = 6, FRONT_IN1 = A2, FRONT_IN2 = A3;
const uint8_t ENC_A = 2, ENC_B = 3;
const int8_t IMU_SIGN = 1;     // tilt must read + when leaning to the BO motor side
const int8_t MOTOR_SIGN = 1;   // + command must move the front wheel to that same side
const int8_t ENC_SIGN = 1;     // that movement must count up
// ---- GUESS values: measure these ----
const float COUNTS_PER_REV = 990.0f;   // encoder counts per wheel turn (rising edges of A)
const float WHEEL_M = 0.059f * PI;     // front wheel circumference
const float VMAX = 0.90f;              // front wheel speed at PWM 255, m/s
const int   DEADBAND = 50;             // PWM needed to start moving
const float DT = 0.005f, ALPHA = 0.998f;
const float FALL_RAD = 0.26f;          // 15 deg
const float ARM_RAD = 0.052f;          // 3 deg
const uint8_t MPU = 0x68;

volatile long counts = 0;
float tilt = 0, rate = 0, trim = 0, gyroBias = 0, accTilt = 0;
float wheelPos = 0, wheelVel = 0;
long lastCounts = 0;
uint8_t active = 1, tick = 0, printTick = 0;

bool armed=false, pulse=false, zeroed=false, useRL=RL_DEFAULT, printing=false;
uint32_t nextUs, started;
uint16_t still=0;
uint8_t stall=0, saturated=0;
int lastPWM=0;
void encoderISR() {
  counts += (digitalRead(ENC_B) ? -1 : 1) * ENC_SIGN;
}

bool writeReg(uint8_t reg, uint8_t value) {
  Wire.beginTransmission(MPU);
  Wire.write(reg);
  Wire.write(value);
  return Wire.endTransmission()==0;
}

// Reads roll accelerometer angle (rad) and roll rate (rad/s). False on I2C fault.
bool readIMU(float &angle, float &gyro) {
  Wire.beginTransmission(MPU);
  Wire.write(0x3B);
  if (Wire.endTransmission(false) != 0) return false;
  if (Wire.requestFrom(MPU, (uint8_t)14) != 14) return false;
  int16_t raw[7];
  for (uint8_t i = 0; i < 7; i++) {
    uint8_t hi = Wire.read();
    uint8_t lo = Wire.read();
    raw[i] = (int16_t)((hi << 8) | lo);
  }
  // Assumes IMU X points to the nose, Y to the BO motor side, Z up.
  if (raw[2]<6000) return false;
  angle = IMU_SIGN * atan2(-(float)raw[SWAP_XY?0:1], (float)raw[2]);
  gyro = (SWAP_XY?1:-1)*IMU_SIGN * (raw[SWAP_XY?5:4] / 65.5f) * DEG_TO_RAD;
  return true;
}

// L298N: IN1/IN2 set direction, EN sets speed
void setMotor(uint8_t en, uint8_t in1, uint8_t in2, int pwm) {
  digitalWrite(in1, pwm > 0 ? HIGH : LOW);
  digitalWrite(in2, pwm < 0 ? HIGH : LOW);
  analogWrite(en, min(abs(pwm), 255));
}

void frontMotor(int pwm) { setMotor(FRONT_EN, FRONT_IN1, FRONT_IN2, pwm); }
void rearMotor(int pwm) { setMotor(REAR_EN, REAR_IN1, REAR_IN2, pwm); }

uint8_t stateNow() {
  float e = tilt - trim;
  uint8_t mag = fabs(e) < 0.017f ? 0 : (fabs(e) < 0.052f ? 1 : 2);
  uint8_t trend = fabs(rate) < 0.1f ? 1 : (e * rate > 0 ? 2 : 0);
  float speed = 0.0f;
  uint8_t nav = speed < 0.05f ? 0 : (speed < 0.25f ? 1 : 2);
  return ((mag * 3 + trend) * 3 + nav) * 3 + active;
}


void stopAll(){
  if(STAGE){ frontMotor(0); rearMotor(0); }
  armed=pulse=false; still=0; lastPWM=0;
}
void fault(){
  stopAll();
  Serial.println(F("FAULT IMU or timing. Reset."));
  while(true){}
}
void setup(){
  Serial.begin(115200);
  if(STAGE){
    const byte pins[]={FRONT_EN,REAR_EN,FRONT_IN1,FRONT_IN2,REAR_IN1,REAR_IN2};
    for(byte p:pins) pinMode(p,OUTPUT);
    stopAll();
  }
  pinMode(ENC_A,INPUT_PULLUP); pinMode(ENC_B,INPUT_PULLUP);
  attachInterrupt(digitalPinToInterrupt(ENC_A),encoderISR,RISING);
  Wire.begin(); Wire.setClock(400000); Wire.setWireTimeout(2500,true);
  delay(150);
  if(!writeReg(0x6B,0)||!writeReg(0x1A,3)||!writeReg(0x1B,8)||!writeReg(0x1C,0)) fault();
  Serial.println(F("Hold upright and still"));
  float g,first=0;
  for(int i=0;i<500;i++){
    if(!readIMU(accTilt,g)||fabs(g)>0.1f)fault();
    if(!i)first=accTilt;
    if(fabs(accTilt-first)>0.025f)fault();
    gyroBias+=g; tilt+=accTilt; delay(4);
  }
  gyroBias/=500; tilt/=500;
  Serial.print(F("Ready stage ")); Serial.println(STAGE);
  nextUs=micros();
}
void loop(){
  if(Serial.available()){
    char c=Serial.read();
    if(c=='x'){stopAll(); Serial.println(F("Stopped")); return;}
    if(!armed&&!pulse){
      if(c=='t')printing=!printing;
      if(c=='z' && still>=200 && fabs(tilt)<0.26f){
        trim=tilt; zeroed=true; Serial.println(F("Zero saved until reset"));
      }
      if(c=='r'){useRL=!useRL;Serial.println(useRL?F("RL"):F("K1"));}
      if(c=='m' && STAGE==1 && still>=200){
        started=millis(); pulse=true; frontMotor(TEST_PWM*MOTOR_SIGN);
      }
      if(c=='a' && STAGE==2 && still>=200 && zeroed && fabs(tilt-trim)<ARM_RAD){
        started=millis(); armed=true; active=1; tick=stall=saturated=0;
        wheelPos=wheelVel=0;
        noInterrupts();lastCounts=counts;interrupts();
        Serial.println(F("Armed"));
      }
    }
  }
  if(pulse && millis()-started>=120){stopAll();Serial.println(F("Pulse done"));}
  int32_t late=micros()-nextUs;
  if(late<0)return;
  if(late>2500)fault();
  nextUs+=5000;
  float gyro;
  if(!readIMU(accTilt,gyro)||Wire.getWireTimeoutFlag())fault();
  rate=gyro-gyroBias;
  tilt=ALPHA*(tilt+rate*DT)+(1-ALPHA)*accTilt;
  noInterrupts();long now=counts;interrupts();
  long delta=now-lastCounts; lastCounts=now;
  float step=delta*WHEEL_M/COUNTS_PER_REV;
  wheelPos+=step; wheelVel+=0.3f*(step/DT-wheelVel);
  if(!delta && fabs(rate)<0.04f && fabs(accTilt-tilt)<0.035f){
    if(still<500)still++;
  }else still=0;
  float error=tilt-trim;
  if(armed){
    stall=(!delta && abs(lastPWM)>=TEST_PWM)?stall+1:0;
    saturated=(abs(lastPWM)>=PWM_LIMIT)?saturated+1:0;
    if(fabs(error)>FALL_RAD||fabs(rate)>4||fabs(wheelPos)>0.12f||
       stall>=20||saturated>=30||millis()-started>=RUN_MS){
      stopAll();Serial.println(F("Stopped limit/time"));return;
    }
    if(++tick==20){
      tick=0;
      byte s=stateNow(), best=1;
      if(useRL && fabs(error)<0.087f){
        for(byte j=0;j<3;j++)
          if((int8_t)pgm_read_byte(&QTABLE[s][j])>(int8_t)pgm_read_byte(&QTABLE[s][best]))best=j;
      }
      active=best;
    }
    if(fabs(error)>=0.087f)active=1;
    const float *k=K[active];
    float cmd=-(k[0]*error+k[1]*rate+k[2]*wheelPos+k[3]*wheelVel);
    cmd=constrain(cmd,-VMAX,VMAX);
    int pwm=fabs(cmd)<0.01f?0:DEADBAND+fabs(cmd)*(255-DEADBAND)/VMAX;
    lastPWM=(cmd<0?-1:1)*min(pwm,PWM_LIMIT);
    frontMotor(MOTOR_SIGN*lastPWM);
  }
  if(printing && ++printTick>=20){
    printTick=0;
    if(Serial.availableForWrite()>=55){
      Serial.print(error*RAD_TO_DEG,2); Serial.print(',');
      Serial.print(rate*RAD_TO_DEG,1); Serial.print(',');
      Serial.print(now); Serial.print(','); Serial.print(active); Serial.print(',');
      Serial.print(lastPWM); Serial.print(','); Serial.println(still>=200);
    }
  }
}
