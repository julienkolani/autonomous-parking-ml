# Autonomous Parking ML

Système de créneau automatique pour véhicule utilisant la fusion de capteurs et le machine learning.

## Présentation

Collecte de données réelles depuis un accéléromètre MPU6050 et des capteurs de distance ADC. Implémentation de l'algorithme ALAGO (Autonomous Lateral Guidance Optimization) pour détecter et exécuter les manœuvres de créneau. Un modèle scikit-learn entraîné prédit l'état de la manœuvre en temps réel.

## Fonctionnalités

- Collecte de données multi-capteurs (accéléromètre, distance, servo)
- 30+ fichiers CSV de sessions réelles
- Algorithme ALAGO de guidage latéral autonome
- Modèle scikit-learn entraîné (model_train.pkl)

## Stack technique

- Python, scikit-learn, NumPy
- Matériel : MPU6050, capteurs ADC, servo

## Utilisation

```bash
pip install -r requirements.txt
python ALAGO_v2.py
```
