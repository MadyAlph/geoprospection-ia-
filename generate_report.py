import pandas as pd

# Charger le jeu de données final
df = pd.read_csv("cibles_geologiques_finales.csv")

# Trier par score
df_sorted = df.sort_values(by='score_prospection', ascending=False)

report_content = f"""==================================================
RAPPORT DE SYNTHÈSE - GÉOPROSPECTION PAR IA & SATELLITE
==================================================

Zone d'étude : Socle Birimien (Afrique de l'Ouest)
Modèle d'IA utilisé : Isolation Forest (Détection d'anomalies)
Nombre de cibles identifiées : {len(df)}

--------------------------------------------------
TOP 5 DES CIBLES PRIORITAIRES DE TERRAIN
--------------------------------------------------
"""

for i, (_, row) in enumerate(df_sorted.head(5).iterrows(), 1):
 report_content += f"""
Cible N°{i}
 - Coordonnées (Lon, Lat) : {row['longitude']:.6f}, {row['latitude']:.6f}
 - Score de prospection : {row['score_prospection']:.2f} / 100
 - Ratio Oxydes de fer : {row['Iron_Oxide']:.2f}
 - Ratio Argiles : {row['Clay_Minerals']:.2f}
 - Altitude (SRTM MNT) : {row['elevation_m']} m
 - Pente du terrain : {row['pente_degres']:.2f}°
"""

report_content += """
--------------------------------------------------
RECOMMANDATIONS POUR LE SUIVI SUR LE TERRAIN :
1. Privilégier les cibles présentant des pentes faibles (< 5°) pour limiter les altérations colluviales.
2. Effectuer des prélèvements de sols/roches ciblés aux coordonnées du Top 5 pour validation géochimique.
==================================================
"""

# Sauvegarde
with open("rapport_prospection.txt", "w", encoding="utf-8") as f:
 f.write(report_content)

print("Rapport généré avec succès dans 'rapport_prospection.txt' !")
print(report_content)