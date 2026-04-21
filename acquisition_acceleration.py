import math
import board
import adafruit_mpu6050

# Instance I2C (protocole)
i2c = board.I2C()  # Utilise les broches board.SCL and board.SDA

# Instance MPU (capteur)
mpu = adafruit_mpu6050.MPU6050(i2c)


acceleration = 0.0

while True:
    # ⚠ Important
    # Récupérer les valeurs depuis le capteur
    ax, ay, az = mpu.acceleration

    # Calculer l'accélération
    acceleration = math.sqrt(ax**2 + ay**2)

    # Affichez l'accélération en temps réel
    print("Accélération en temps réel : ", acceleration, end='\r')
