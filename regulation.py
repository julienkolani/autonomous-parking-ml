import time
import pandas as pd
import math

def time_heure(temps):
    temps = temps *60*60
    return temps

def en_mettre(value):
    value = value * 10**-2
    return value

def en_cm(value):
    value = value * 10**2
    return value

def en_cm_sec(value):
    value = value * 100
    return value
    
def convert_distance(value, gain=1):
    # Conversion constants
    MAX_VOLTAGE = 4.096  # Maximum voltage range for gain of 1
    ADC_RESOLUTION = 65535  # 16-bit ADC resolution
    
    # Calculate voltage
    voltage = (value / ADC_RESOLUTION) * MAX_VOLTAGE / gain
    
    # Assuming the analog signal corresponds to a distance using some sensor-specific formula
    # You'll need to replace this with the actual conversion formula for your specific sensor
    # For demonstration purposes, let's assume a linear relationship between voltage and distance
    # Replace this with your sensor's actual conversion formula
    distance = voltage * 10  # Example linear conversion
    
    return distance

""" 
# Example usage
adc_value = 2048  # Replace this with the actual ADC value you read
distance, voltage = convert_value_to_distance_and_voltage(adc_value)

print(f"ADC Value: {adc_value}")
print(f"Distance: {distance} cm")
print(f"Voltage: {voltage} V")
"""
    
def regulation_distance(new_value, precedent_value):
    if((new_value - precedent_value >= 1)):
        value = new_value
    else:
        value = precedent_value
    return value
        
def regulation_angle(new_value, precedent_value):
    if((new_value - precedent_value >= 1)):
        value = new_value
    else:
        value = precedent_value
    return value

def regulation_time(new_value, precedent_value):
    if((new_value - precedent_value >= 1)):
        value = new_value
    else:
        value = precedent_value
    return value

def regulation_capteur(new_value, precedent_value):
    if((new_value - precedent_value >= 1)):
        value = new_value
    else:
        value = precedent_value
    return value


# prend (12.3456789,2) et renvoie : 12.34
def truncate_decimal(value, decimal_places):
    factor = 10 ** decimal_places
    truncated_value = int(value * factor) / factor
    return truncated_value

def truncate_dataframe(df,decimal_places_dict):

    # Définir le nombre maximal de chiffres après la virgule pour chaque colonne
    #decimal_places_dict = {'Col1': 2, 'Col2': 3}

    # Créer un nouveau DataFrame avec les valeurs tronquées
    new_df = df.copy()

    for col, places in decimal_places_dict.items():
        print(new_df[col])
        new_df[col] = [round(value, places) for value in new_df[col]]
    # Afficher le DataFrame résultant
    return new_df


def normalisation_data(df,seuils):

    # Définir les seuils pour chaque colonne
    #seuils = {'Col1': 10, 'Col2': 15, 'Col3': 0.5}

    # Créer un nouveau DataFrame vide avec les mêmes colonnes que df
    new_df = df.copy()

    # Parcourir les colonnes et appliquer la condition de seuil
    for col, seuil in seuils.items():
        new_values = []
        previous_value = df[col][0]  # Première valeur de la colonne

        
        for value in df[col]:
            if abs(value - previous_value) <= seuil:
                new_values.append(previous_value)
            else:
                new_values.append(value)
                previous_value = value
            print(previous_value,value)
        new_df[col] = new_values

    # Afficher le nouveau DataFrame avec les seuils appliqués
    return new_df


def update_values(data,actual_time,wz,ax,ay,throttle,steering,d1,d2,d3,d4):
    
    data["temps"].append(actual_time)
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
    
def acceleration_total(x,y):
    acceleration = math.sqrt(x**2 + y**2)
    return acceleration
