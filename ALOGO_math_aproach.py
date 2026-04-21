from Adafruit_ADS1x15 import ADS1115
from adafruit_servokit import ServoKit
import numpy as np
import time 

kit = ServoKit(channels=16)

adc = ADS1115()
adc_gain = 1
adc_values = [0] * 4
d1, d2, d3, d4 = adc_values
for i in range(4):
    adc_values[i] = adc.read_adc(i, gain=adc_gain)
d1, d2, d3, d4 = adc_values

Lv=0.27              #longueur du véhicule
ev=0.15              #largeur du véhicule
D=d1/100        #distance latérale
Lt = 0.18
L = 0.40 
e_t = 0.06
Lf = 0.02
La = 0.01
R = (np.sqrt(2) /4 ) * (L - La -Lf)
P = 0.18
angle = np.zeros(60)

for i in range(30):
    angle[i] = np.arctan(Lt/(e_t-R))
for i in range(30):
    angle[i] = - np.arctan(Lt/(e_t-R))
for angl in angle:
    kit.servo[0].angle = (90-angl)
    kit.continuous_servo[1].throttle = -P
    time.sleep(0.5)
