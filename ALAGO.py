import math
import board
import adafruit_mpu6050
from Adafruit_ADS1x15 import ADS1115
from adafruit_servokit import ServoKit
import numpy as np
import time 

# Instance I2C (protocole)
i2c = board.I2C()  # Utilise les broches board.SCL and board.SDA

# Instance MPU (capteur)
mpu = adafruit_mpu6050.MPU6050(i2c)

kit = ServoKit(channels=16)
adc = ADS1115()
adc_gain = 1

# Fonction pour lire les valeurs ADC et les convertir en distance
def read_distance(channel):
    value = adc.read_adc(channel, gain=adc_gain)
    distance = value / 100  # Conversion de la valeur ADC en centimètre
    print(distance)
    return distance

# def ajustement_fin(d1,d4,P,dc = 0.2,bruit = 0.005, espace_avant = 0.05):
#     if d1-d4 < 0:
#         signe = 1
#     else:
#         signe = -1
#     beta = np.degrees(np.arcsin(abs(d1-d4)/dc))
#     for i in range(5):
#         d1 = read_distance(0)
#         d2 = read_distance(1)
#         d4 = read_distance(3)
#         if abs(d1-d4)<bruit:
#             break
#         elif d2 < espace_avant:
#             break
#         else:
#             kit.servo[0].angle = 90 - signe*beta
#             kit.continuous_servo[1].throttle = P
#         time.sleep(0.1)
#     kit.servo[0].angle = 90
#     kit.continuous_servo[1].throttle = 0

# Paramètres de géométrie du véhicule
Lv = 0.27              # Longueur du véhicule
ev = 0.15              # Largeur du véhicule
Lt = 0.18              # Distance entre le train avant et arrière
L = 0.40               # Espace libre pour le créneau
e_t = 0.06             # Moitié de la distance entre deux pneus
Lf = 0.02              # Voir figure
La = 0.01              # Espace libre à l'arrière
R = (np.sqrt(2) / 4) * (L - La - Lf)
P = 0.16

# Lecture des distances latérales
d1 = read_distance(0)
d2 = read_distance(1)
d3 = read_distance(2)
d4 = read_distance(3)

def detection_place(P,Lv = 0.3):
    D = read_distance(1)
    d= 0
    kit.servo[0].angle = 90
    kit.continuous_servo[1].throttle = P
    for i in range(10):
        d1 = read_distance(1)
        if d1 > D + 0.20:
            ax, ay, az = mpu.acceleration
            acceleration = math.sqrt(ax**2 + ay**2)
            d += (1/2)*(acceleration)*0.1**2
            if d > Lv +0.1:
                break
        time.sleep(0.1)
    kit.servo[0].angle = 90
    kit.continuous_servo[1].throttle = 0

# Calcul des angles en tenant compte de l'adhérence au sol
def calculate_angles(d4):
    angle = np.zeros(4)
    for i in range(2):
        # Compensation basée sur la distance latérale et la friction
        # Plus grande la distance (d1 ou d2), moins d'angle pour améliorer l'adhérence
        #compensation = (0.05 - d4)  # Ajustez ce facteur selon vos besoins
        angle[i] = -(np.arctan(Lt / (e_t - R)))*(180/np.pi)
        angle[i + 2] = (np.arctan(Lt / (e_t - R)))*(180/np.pi)
    return angle

# Mouvement des roues en fonction des angles calculés
def move_wheels(angles,P):
    for angl in angles:
        kit.servo[0].angle = 90 - angl
        kit.continuous_servo[1].throttle = -P
        time.sleep(0.5)
    kit.servo[0].angle = 90
    kit.continuous_servo[1].throttle = 0
#détection de place 
#detection_place(0.135)
# Lecture des distances et calcul des angles
angles = calculate_angles(d1)
kit.continuous_servo[1].throttle = -1
time.sleep(5)
#manoeuvre
move_wheels(angles, P)
# d1 = read_distance(0)
# d4 = read_distance(3)
#ajustement fin créneau
#ajustement_fin(d1,d4,P)