import pandas as pd
import folium

# 1. Charger l'ensemble des données et les anomalies cibles
df_all = pd.read_csv("dataset_geoprospection.csv")
cibles = pd.read_csv("cibles_geologiques.csv")

print(f"Chargement de {len(cibles)} cibles prioritaires pour la cartographie...")

# 2. Centre de la carte (moyenne des coordonnées)
center_lat = cibles['latitude'].mean()
center_lon = cibles['longitude'].mean()

# 3. Créer la carte interactive avec un fond satellite
map_targets = folium.Map(
 location=[center_lat, center_lon],
 zoom_start=9,
 tiles='https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}',
 attr='Esri World Imagery'
)

# 4. Ajouter les points normaux (petits cercles bleus)
for _, row in df_all.iterrows():
 folium.CircleMarker(
 location=[row['latitude'], row['longitude']],
 radius=2,
 color='blue',
 fill=True,
 fill_opacity=0.3
 ).add_to(map_targets)

# 5. Ajouter les cibles prioritaires (marqueurs rouges avec détails)
for _, row in cibles.iterrows():
 popup_text = f"""
 <b>Cible Géologique</b><br>
 Lat: {row['latitude']:.4f}<br>
 Lon: {row['longitude']:.4f}<br>
 Oxydes de fer: {row['Iron_Oxide']:.2f}<br>
 Argiles: {row['Clay_Minerals']:.2f}
 """
 folium.CircleMarker(
 location=[row['latitude'], row['longitude']],
 radius=6,
 color='red',
 fill=True,
 fill_color='red',
 fill_opacity=0.9,
 popup=popup_text
 ).add_to(map_targets)

# 6. Sauvegarder la carte interactive HTML
map_output = "carte_cibles_geologiques.html"
map_targets.save(map_output)

print(f"Carte générée avec succès ! Ouvre le fichier '{map_output}' dans ton navigateur.")