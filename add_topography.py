import ee
import pandas as pd

# 1. Initialisation
ee.Initialize(project='geoprospection-ia')
print("Extraction des données topographiques MNT (SRTM 30m)...")

# 2. Charger le jeu de cibles classées
cibles = pd.read_csv("cibles_prioritaires_classees.csv")

# 3. Charger le MNT SRTM et calculer la pente
srtm = ee.Image('USGS/SRTMGL1_003')
elevation = srtm.select('elevation')
slope = ee.Terrain.slope(elevation)

topo_dataset = elevation.addBands(slope)

# 4. Extraire l'altitude et la pente pour chaque cible
points = [ee.Feature(ee.Geometry.Point([row['longitude'], row['latitude']]), {'id': idx}) 
 for idx, row in cibles.iterrows()]

fc = ee.FeatureCollection(points)
sampled = topo_dataset.reduceRegions(
 collection=fc,
 reducer=ee.Reducer.first(),
 scale=30
)

# 5. Fusionner avec le DataFrame existant
topo_data = sampled.getInfo()['features']
elevations = []
slopes = []

for f in topo_data:
 props = f['properties']
 elevations.append(props.get('elevation', 0))
 slopes.append(props.get('slope', 0))

cibles['elevation_m'] = elevations
cibles['pente_degres'] = slopes

# 6. Sauvegarder le jeu de données final enrichi
output_final = "cibles_geologiques_finales.csv"
cibles.to_csv(output_final, index=False)

print(f"Extraction MNT réussie ! Résultat enregistré dans '{output_final}'.")
print("\nTop 5 des cibles avec données de relief (Altitude & Pente) :")
print(cibles[['longitude', 'latitude', 'score_prospection', 'elevation_m', 'pente_degres']].head())