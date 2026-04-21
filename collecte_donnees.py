import pygame
import time
from Adafruit_ADS1x15 import ADS1115

from board import I2C
from adafruit_mpu6050 import MPU6050
from adafruit_servokit import ServoKit

pygame.init()
pygame.joystick.init()

i2c = I2C()
mpu = MPU6050(i2c)
kit = ServoKit(channels=16)
adc = ADS1115()

if pygame.joystick.get_count() < 1:
    raise ValueError("Manette PS3 non détectée.")

joystick = pygame.joystick.Joystick(0)
joystick.init()

def mape(x, in_min, in_max, out_min, out_max):
    v = ((x - in_min)*(out_max - out_min))/(in_max - in_min) + out_min
    return v

a_pressed = False
b_pressed = False

while not a_pressed:
    pygame.event.pump()
    a_pressed = joystick.get_button(2)

previous_time = time.time()
adc_gain = 1
adc_values = [0] * 4
d1, d2, d3, d4 = adc_values

while not b_pressed:
    pygame.event.pump()
    b_pressed = joystick.get_button(1)

    steering = int(mape(joystick.get_axis(0), -1, 1, 180, 0))
    throttle = mape(joystick.get_axis(3), 1, -1, -0.2, 0.2)

    _, _, wz = mpu.gyro
    ax, ay, _ = mpu.acceleration

    delta_time = time.time() - previous_time

    if abs(delta_time - 0.5) <= 0.1:   # Toutes les 500ms environ
        previous_time = time.time()
        for i in range(4):
            adc_values[i] = adc.read_adc(i, gain=adc_gain)
        d1, d2, d3, d4 = adc_values
    
    kit.continuous_servo[1].throttle = throttle
    kit.servo[0].angle = steering

    print(f"AccelX: {ax:.4f} -- AccelY: {ay:.4f} -- AngleZ: {wz:.4f} -- Dist | {d1} | {d2} | {d3} | {d4} |" ,end = "\r")
