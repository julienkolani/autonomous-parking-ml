from board import I2C
from adafruit_mpu6050 import MPU6050
from Adafruit_ADS1x15 import ADS1115
from adafruit_servokit import ServoKit
from time import sleep
import numpy as np

i2c = I2C()
mpu = MPU6050(i2c)
kit = ServoKit(channels=16)
adc = ADS1115()

# Largeur du véhicule
ev = 13
# Puissance utilisée
P = 0.16


def read_distance(channel):
    value = adc.read_adc(channel, gain=1)
    distance = 0.02 * (round(value / 1000) - 32.5)**2 # Conversion de la valeur ADC en centimètre
    return distance


def rotate(angle):
    if angle < 0 or angle > 180:
        raise ValueError(f"Valeur d'angle {angle} hors limites")
    kit.servo[0].angle = angle


def move(power):
    if power < -1 or power > 1:
        raise ValueError(f"Valeur de puissance {power} hors limites")
    kit.continuous_servo[1].throttle = power


def reset_wheels():
    rotate(90)
    move(0)


def activate_reverse():
    for power in np.linspace(0, -1, 100):
        move(power)
        sleep(0.01)

    for power in np.linspace(-1, 0, 100):
        move(power)
        sleep(0.01)


def forward(total_sleep_time, angle=90):
    global P

    rotate(angle)
    move(P)
    sleep(total_sleep_time / 3)
    move(0)
    sleep(total_sleep_time / 3)


def detection_place(lv=0.3):
    global P

    max_detection_duration = 25.0
    detection_duration = 0.0
    detection_iteration_duration = 0.4

    d2, d3 = 0, 0

    wheel_angle = 90

    while detection_duration < max_detection_duration:
        d2, d3 = read_distance(1), read_distance(2)

        print(f"Duree: {detection_duration:.2f} -- d2: {d2:.2f} -- d3: {d3:.2f}")

        if abs(d2 - d3) <= 3 and (d3 > ev or d2 > ev): # and (road_width - ev) + d2 > ev:
            break

        forward(detection_iteration_duration, wheel_angle)

        detection_duration += detection_iteration_duration

        if (detection_duration // detection_iteration_duration) % 2 == 0:
            wheel_angle += 10
        else:
            wheel_angle = 90

    sleep(1)

    for i in range(30):
        forward(detection_iteration_duration, wheel_angle)

        if i % 2 == 0:
            wheel_angle += 18
        else:
            wheel_angle = 90

        d3 = read_distance(1)

        print(f"Step: {i} -- d3: {d3:.2f}")

    reset_wheels()


def park():
    global P
    
    pw_corr = -0.02
    rotate(0)
    move(-P+pw_corr)
    sleep(1.15)
    rotate(180)
    move(-P+pw_corr)
    sleep(0.95)


def adjust():
    i = 0
    d1, d4 = 4, 0
    wheel_angle = 90

    while not abs(d1 - d4) <= 2:
        d1, d4 = read_distance(0), read_distance(3)
        forward(0.4, wheel_angle)
        
        if i % 2 == 0:
            wheel_angle += 10
        else:
            wheel_angle -= 10

        i += 1

if __name__ == "__main__":
    reset_wheels()
    
    # détection de place
    detection_place()
    
    reset_wheels()

    # permettre à la voiture de reculer
    activate_reverse()

    reset_wheels()

    # manoeuvre
    park()

    reset_wheels()

    # ajustement fin créneau
    adjust()

    reset_wheels()
