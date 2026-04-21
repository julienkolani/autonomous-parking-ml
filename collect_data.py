from Adafruit_ADS1x15 import ADS1115
from adafruit_mpu6050 import MPU6050
from adafruit_servokit import ServoKit
from board import I2C
from regulation import *
import pandas as pd
import pygame
import time
import math
import datetime

pygame.init()
pygame.joystick.init()

######################################################################## Initialisations

data_path = f"collect_{datetime.datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}.csv"

data = {"temps":[],"angle":[],"acceleration_x":[],"acceleration_y":[],"throttle":[],"steering":[],"acceleration":[],"capteur1":[],"capteur2":[],"capteur3":[],"capteur4":[],}

seuils = {"temps":0,"angle":0,"acceleration_x":0,"acceleration_y":0,"throttle":0,"steering":0,"acceleration":0,"capteur1":0,"capteur2":0,"capteur3":0,"capteur4":0,}

tronquature = {"temps":4,"angle":4,"acceleration_x":6,"acceleration_y":6,"throttle":6,"steering":6,"acceleration":6,"capteur1":6,"capteur2":6,"capteur3":6,"capteur4":6,}

start_time = time.time()

########################################################################

i2c = I2C()
mpu = MPU6050(i2c)
kit = ServoKit(channels=16)
adc = ADS1115()

if pygame.joystick.get_count() < 1:
    raise ValueError("Manette PS3 non détectée.")

print("************************collecting data*****************************")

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

    #print(f"AccelX: {ax:.4f} -- AccelY: {ay:.4f} -- AngleZ: {wz:.4f} -- Dist | {d1} | {d2} | {d3} | {d4} |" ,end = "\r")

    ###########################################################################
    
    actual_time = time.time() - start_time
    
    base_time = actual_time
    
    """ 
    data["temps"].append(time_secondes(actual_time))
    data["angle"].append(wz)
    data["acceleration_x"].append(en_cm_sec(ax))
    data["acceleration_y"].append(en_cm_sec(ay))
    data["throttle"].append(throttle)
    data["steering"].append(steering)
    data["acceleration"].append(en_cm_sec(acceleration_total(ax,ay)))
    data["capteur1"].append(convert_distance(d1))
    data["capteur2"].append(convert_distance(d2))
    data["capteur3"].append(convert_distance(d3))
    data["capteur4"].append(convert_distance(d4))
    """
    try :
        print(throttle)
        update_values(data,actual_time,wz,ax,ay,throttle,steering,d1,d2,d3,d4)
        print ("Add value")
    except :
        print ("Error de mise a jour des données")
    
    #print(f"\n\ntemps: {data['temps']:.4f} -- AccelY: {ay:.4f} -- AngleZ: {wz:.4f} -- Dist | {d1} | {d2} | {d3} | {d4} |" ,end = "\r")

df = pd.DataFrame.from_dict(data)
print(df.info(),"\n", df.head())    
df = truncate_dataframe(df,tronquature)
    
df = normalisation_data(df,seuils)

df.to_csv(data_path,index=False,sep=';')

print(df.head())

print("************************end collecting*****************************")

###########################################################################

"""
Notes : 

time in seconds
acceleration en m/s convertis en cm/s
puissance est un facteur de ratio
distance convertis en cm
"""
