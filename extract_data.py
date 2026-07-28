import ee

# 1. Initialisation avec ton projet valide
ee.Initialize(project='geoprospection-ia')

print("Connexion à Google Earth Engine réussie !")

# 2. Zone d'intérêt en Afrique de l'Ouest (Birimien)
roi = ee.Geometry.BBox(-3.5, 6.5, -2.5, 7.5) 

# 3. Charger les images Sentinel-2
sentinel = (
 ee.ImageCollection('COPERNICUS/S2_SR_HARMONIZED')
 .filterBounds(roi)
 .filterDate('2023-01-01', '2023-12-31')
 .filter(ee.Filter.lt('CLOUDY_PIXEL_PERCENTAGE', 10))
 .median()
)

# 4. Calculer des ratios spectraux géologiques
iron_oxide = sentinel.select('B11').divide(sentinel.select('B8')).rename('Iron_Oxide')
ferrous_minerals = sentinel.select('B11').divide(sentinel.select('B12')).rename('Ferrous_Minerals')

spectral_features = sentinel.select(['B2', 'B3', 'B4', 'B8', 'B11', 'B12']).addBands([iron_oxide, ferrous_minerals])

print("Indices minéralogiques calculés avec succès sur la zone cible !")