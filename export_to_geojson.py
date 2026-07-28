import pandas as pd
import json

# 1. Charger le fichier des cibles classées
df = pd.read_csv("cibles_prioritaires_classees.csv")
print(f"Conversion de {len(df)} cibles en format GeoJSON...")

# 2. Construction de la structure GeoJSON (FeatureCollection)
geojson = {
 "type": "FeatureCollection",
 "features": []
}

for _, row in df.iterrows():
 feature = {
 "type": "Feature",
 "geometry": {
 "type": "Point",
 "coordinates": [float(row['longitude']), float(row['latitude'])]
 },
 "properties": {
 "rank_score": round(row['score_prospection'], 2),
 "iron_oxide": round(row['Iron_Oxide'], 2),
 "clay_minerals": round(row['Clay_Minerals'], 2),
 "ferrous_minerals": round(row['Ferrous_Minerals'], 2)
 }
 }
 geojson["features"].append(feature)

# 3. Sauvegarder dans un fichier .geojson
output_filename = "cibles_geologiques.geojson"
with open(output_filename, "w", encoding="utf-8") as f:
 json.dump(geojson, f, indent=4)

print(f"Exportation réussie ! Fichier disponible : '{output_filename}'")