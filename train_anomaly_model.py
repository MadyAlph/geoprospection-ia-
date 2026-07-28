import pandas as pd
import numpy as np
from sklearn.ensemble import IsolationForest
import matplotlib.pyplot as plt

# 1. Charger le jeu de données
df = pd.read_csv("dataset_geoprospection.csv")
print(f"Jeu de données chargé : {len(df)} échantillons.")

# 2. Sélectionner les variables pour l'IA (features)
features = ['B2', 'B3', 'B4', 'B8', 'B11', 'B12', 'Clay_Minerals', 'Ferrous_Minerals', 'Iron_Oxide']
X = df[features]

# 3. Entraîner le modèle de détection d'anomalies (Isolation Forest)
# contamination=0.05 signifie qu'on cherche les 5% de pixels les plus atypiques
model = IsolationForest(contamination=0.05, random_state=42)
df['anomaly_score'] = model.fit_predict(X)

# anomaly_score vaut -1 pour les anomalies et 1 pour les points normaux
anomalies = df[df['anomaly_score'] == -1]

print(f"\nNombre d'anomalies minéralogiques détectées : {len(anomalies)}")
print("\nAperçu des zones anormales cibles :")
print(anomalies[['longitude', 'latitude', 'Iron_Oxide', 'Clay_Minerals']].head())

# 4. Sauvegarder les cibles détectées
anomalies.to_csv("cibles_geologiques.csv", index=False)
print("\nLes cibles prioritaires ont été enregistrées dans 'cibles_geologiques.csv'.")