import math
import time
import board
import adafruit_mpu6050

# Instance I2C (protocole)
i2c = board.I2C()  # Utilise les broches board.SCL and board.SDA

# Instance MPU (capteur)
mpu = adafruit_mpu6050.MPU6050(i2c)

# Variables pour des calculs sur l'angle
angle = 0.0
previous_time = time.time()

while True:
    # ⚠ Important
    # Récupérer les valeurs depuis le capteur
    wx, wy, wz = mpu.gyro
    
    # Calculer le temps écoulé depuis la dernière mesure
    current_time = time.time()
    elapsed_time = current_time - previous_time
    
    # Calculer la variation d'angle
    delta_angle_rad = wz * elapsed_time
    
    # Conversion en degrés
    delta_angle = math.degrees(delta_angle_rad)
    
    # Mettre à jour l'angle
    if abs(delta_angle) >= 0.01:
        angle += delta_angle

    # Mettre à jour le temps précédent pour la prochaine itération
    previous_time = current_time
    
    # Affichez l'angle en temps réel
    print("Angle en temps réel : ", angle)
