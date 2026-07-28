import ee
import pandas as pd

# 1. Initialisation
ee.Initialize(project='geoprospection-ia')
print("Initialisation Earth Engine...")

# 2. Zone d'intérêt (Birimien)
roi = ee.Geometry.BBox(-3.5, 6.5, -2.5, 7.5)

# 3. Traitement des images Sentinel-2
sentinel = (
 ee.ImageCollection('COPERNICUS/S2_SR_HARMONIZED')
 .filterBounds(roi)
 .filterDate('2023-01-01', '2023-12-31')
 .filter(ee.Filter.lt('CLOUDY_PIXEL_PERCENTAGE', 10))
 .median()
)

# 4. Ratios spectraux géologiques
iron_oxide = sentinel.select('B11').divide(sentinel.select('B8')).rename('Iron_Oxide')
ferrous_minerals = sentinel.select('B11').divide(sentinel.select('B12')).rename('Ferrous_Minerals')
clay_minerals = sentinel.select('B11').divide(sentinel.select('B3')).rename('Clay_Minerals')

# Image multi-bandes finale
dataset = sentinel.select(['B2', 'B3', 'B4', 'B8', 'B11', 'B12']).addBands([
 iron_oxide, 
 ferrous_minerals, 
 clay_minerals
])

# 5. Échantillonnage aléatoire de points sur la zone (ex: 1000 points)
print("Échantillonnage des pixels en cours...")
samples = dataset.sample(
 region=roi,
 scale=30, # Résolution 30m
 numPixels=1000, # Nombre de points de données
 geometries=True # Conserver les coordonnées (Longitude, Latitude)
)

# 6. Conversion en Pandas DataFrame
features = samples.getInfo()['features']
data = []

for f in features:
 props = f['properties']
 coords = f['geometry']['coordinates']
 props['longitude'] = coords[0]
 props['latitude'] = coords[1]
 data.append(props)

df = pd.DataFrame(data)

# 7. Sauvegarde du jeu de données en CSV
output_filename = "dataset_geoprospection.csv"
df.to_csv(output_filename, index=False)

print(f"Extraction terminée avec succès ! {len(df)} points sauvegardés dans '{output_filename}'.")
print(df.head())