from Adafruit_ADS1x15 import ADS1115
from adafruit_mpu6050 import MPU6050
from adafruit_servokit import ServoKit
from board import I2C
from regulation import *
import pandas as pd
import pygame
import time
import joblib
import sklearn
pygame.init()
pygame.joystick.init()

filename="test.csv"
name_model="model_train.pkl"
load_model=joblib.load(name_model)
steering = 0
throttle = 0

i2c = I2C()
mpu = MPU6050(i2c)
kit = ServoKit(channels=16)
adc = ADS1115()

if pygame.joystick.get_count() < 1:
    raise ValueError("Manette PS3 non détectée.")

print("************************Initialisation du créneau*****************************")

joystick = pygame.joystick.Joystick(0)
joystick.init()

a_pressed = False
b_pressed = False

while not a_pressed:
    pygame.event.pump()
    a_pressed = joystick.get_button(2)

previous_time = time.time()
adc_gain = 1
adc_values = [0] * 4
d1, d2, d3, d4 = adc_values

data = pd.read_csv(filename, sep=";")

print(data.head)

for i in data["temps"].values :
    
    pygame.event.pump()
    b_pressed = joystick.get_button(1)

    _, _, wz = mpu.gyro
    ax, ay, _ = mpu.acceleration

    delta_time = time.time() - previous_time

    if abs(delta_time - 0.5) <= 0.1:   # Toutes les 500ms environ
        previous_time = time.time()
        for i in range(4):
            adc_values[i] = adc.read_adc(i, gain=adc_gain)
        d1, d2, d3, d4 = adc_values
        
    if not b_pressed:
    
        data_values = []
        
        data = {"temps":[i],"angle":[wz],"acceleration_x":[en_cm_sec(ax)],"acceleration_y":[en_cm_sec(ay)],"acceleration":[en_cm_sec(acceleration_total(ax,ay))],"capteur1":[convert_distance(d1)],"capteur2":[convert_distance(d2)],"capteur3":[convert_distance(d3)],"capteur4":[convert_distance(d4)]}

        print(data)

        entry = pd.DataFrame.from_dict(data)
        
        prediction = load_model.predict(entry)
        
        predict_df = pd.DataFrame(prediction, columns=["throttle", "steering"])

        steering = predict_df["steering"].values
        
        throttle = predict_df["throttle"].values
    

        print("Hi i am throttle : ", throttle, "\n\nHi i am his bro steering:",steering)
    else :
        
        break
    
    kit.continuous_servo[1].throttle = throttle
    
    kit.servo[0].angle = steering


while b_pressed == True :
    
    print("************************fin du crénaux*****************************")
