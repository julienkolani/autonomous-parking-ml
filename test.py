import pygame

import board
import adafruit_mpu6050
from adafruit_servokit import ServoKit

pygame.init()
pygame.joystick.init()

i2c = board.I2C()
mpu = adafruit_mpu6050.MPU6050(i2c)
kit = ServoKit(channels=16)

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


while not b_pressed:
    pygame.event.pump()
    b_pressed = joystick.get_button(1)

    steering = int(mape(joystick.get_axis(0),-1,1,180,0))
    throttle =mape(joystick.get_axis(3),1,-1,-0.2,0.2)
    _, _, wz = mpu.gyro
    ax, ay, _ = mpu.acceleration
    
    kit.continuous_servo[1].throttle = throttle
    kit.servo[0].angle = steering

    print(f"AccelX: {ax} -- AccelY: {ay} -- AngleZ: {wz}")




