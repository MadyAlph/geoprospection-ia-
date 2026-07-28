import ee
import pandas as pd

# 1. Initialisation
ee.Initialize(project='geoprospection-ia')
print("Calcul de l'indice NDVI sur Sentinel-2...")

# 2. Charger les cibles géologiques avec MNT
cibles = pd.read_csv("cibles_geologiques_finales.csv")

# 3. Zone d'intérêt et image Sentinel-2
roi = ee.Geometry.BBox(-3.5, 6.5, -2.5, 7.5)
sentinel = (
 ee.ImageCollection('COPERNICUS/S2_SR_HARMONIZED')
 .filterBounds(roi)
 .filterDate('2023-01-01', '2023-12-31')
 .filter(ee.Filter.lt('CLOUDY_PIXEL_PERCENTAGE', 10))
 .median()
)

# NDVI = (NIR - RED) / (NIR + RED) -> (B8 - B4) / (B8 + B4)
ndvi = sentinel.normalizedDifference(['B8', 'B4']).rename('NDVI')

# 4. Extraire la valeur NDVI pour chaque cible
points = [ee.Feature(ee.Geometry.Point([row['longitude'], row['latitude']]), {'id': idx}) 
 for idx, row in cibles.iterrows()]

fc = ee.FeatureCollection(points)
sampled = ndvi.reduceRegions(
 collection=fc,
 reducer=ee.Reducer.first(),
 scale=30
)

# 5. Récupération des valeurs
ndvis = [f['properties'].get('NDVI', 0) for f in sampled.getInfo()['features']]
cibles['ndvi'] = ndvis

# Filtrer : On conserve les cibles avec un NDVI < 0.4 (sol nu / faible végétation)
cibles_validees = cibles[cibles['ndvi'] < 0.4].sort_values(by='score_prospection', ascending=False)

cibles_validees.to_csv("cibles_validees_finales.csv", index=False)

print(f"Filtrage terminé ! {len(cibles_validees)} / {len(cibles)} cibles conservées (sol nu / végétation faible).")
print("\nTop 5 des cibles finales validées :")
print(cibles_validees[['longitude', 'latitude', 'score_prospection', 'pente_degres', 'ndvi']].head())