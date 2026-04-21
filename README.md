# Autonomous Parking ML

A real-world autonomous parallel parking system using sensor fusion and machine learning. The project reads data from an MPU6050 accelerometer and ADC distance sensors mounted on a vehicle, collects timestamped CSV datasets from real parking sessions, and trains a scikit-learn classification model to predict the vehicle's parking maneuver state. The core guidance logic is implemented as the ALAGO (Autonomous Lateral Guidance Optimization) algorithm.

## Features

- Real sensor data acquisition from MPU6050 (I2C accelerometer) and ADC distance sensors
- Data collection pipeline with timestamped CSV output per session
- scikit-learn model training and persistence (`model_train.pkl`)
- ALAGO algorithm for autonomous lateral parking guidance
- Vehicle movement and regulation control scripts
- Prediction verification utilities

## Tech Stack

- Python 3
- scikit-learn (machine learning)
- pandas / numpy (data processing)
- RPi.GPIO / smbus (Raspberry Pi sensor interfaces)
- pickle (model serialization)

## Setup

1. Install dependencies:
   ```bash
   pip install scikit-learn pandas numpy smbus2
   ```
2. Collect sensor data (run on a Raspberry Pi with connected sensors):
   ```bash
   python collect_data.py
   ```
3. Train the model:
   ```bash
   python collecte_donnees.py
   ```
4. Run the parking algorithm:
   ```bash
   python ALAGO.py
   ```

## Project Structure

```
ALAGO.py / ALAGO_v2.py      # Core parking guidance algorithm
collecte_donnees.py          # Data collection and model training
collect_data.py              # Raw sensor data capture
acquisition_acceleration.py  # MPU6050 accelerometer interface
acquisition_angle.py         # Angle computation from sensor data
calcul_distance.py           # Distance sensor processing
mouvement_voiture.py         # Vehicle movement control
regulation.py                # Closed-loop regulation
verification_predict.py      # Model prediction verification
collect_*.csv                # Real sensor datasets from parking sessions
model_train.pkl              # Trained scikit-learn model
```
