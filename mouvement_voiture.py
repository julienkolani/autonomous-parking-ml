import pygame
from adafruit_servokit import ServoKit

# Initialiser le module pygame
pygame.init()

# Initialiser la manette PS3
pygame.joystick.init()

# Instancier le module des servomoteurs
kit = ServoKit(channels=16)
kit.servo[0].angle = 90

# Vérifier le nombre de manettes connectées
if pygame.joystick.get_count() < 1:
    raise ValueError("Manette PS3 non détectée.")
 
# Obtenir la première manette (indice 0)
manette = pygame.joystick.Joystick(0)
manette.init()


# Une fonction qui permet de changer l'intervalle d'appartenance
# d'une variable à un autre intervalle
def mape(x, in_min, in_max, out_min, out_max):
    return ((x - in_min) * (out_max - out_min)) / (in_max - in_min) + out_min


# Lire les données de la manette PS3
a_pressed = False   # Bouton A
b_pressed = False   # Bouton B

id_btn_a = 2
id_btn_b = 1

val_min_joystick = -1
val_max_joystick = 1

axe_horiz_joystick_gauche = 0
axe_verti_joystick_droit = 3

angle_min_servo = 0
angle_max_servo = 180

puissance_min_moteur = -0.2
puissance_max_moteur = 0.2

while not a_pressed:
    # Important pour écouter les événements de la manette
    pygame.event.pump()
    a_pressed = manette.get_button(id_btn_a)

while not b_pressed:
    pygame.event.pump()
    b_pressed = manette.get_button(id_btn_b)

    val_joystick_gauche = manette.get_axis(axe_horiz_joystick_gauche)
    val_joystick_droit = manette.get_axis(axe_verti_joystick_droit)

    steering = int(mape(
        val_joystick_gauche,
        val_min_joystick,
        val_max_joystick,
        angle_max_servo,
        angle_min_servo
    ))
    print(steering)

    throttle = mape(
        val_joystick_droit,
        val_max_joystick,
        val_min_joystick,
        puissance_min_moteur,
        puissance_max_moteur
    )
    
    kit.continuous_servo[1].throttle = throttle
    kit.servo[0].angle = steering


    print(f"Throttle: {throttle} steering: {steering}", end="\r")
