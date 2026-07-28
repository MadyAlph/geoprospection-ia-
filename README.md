# GeoProspection-IA 

Plateforme de cartographie prédictive et de géoprospection minière combinant l'imagerie satellite **Sentinel-2**, les données altimétriques **SRTM MNT**, et l'apprentissage automatique (**Isolation Forest**).

## Fonctionnalités
- **Extraction Satellite** : Calcul automatique des ratios minéralogiques (Oxydes de fer, Argiles, Minéraux ferreux) via **Google Earth Engine**.
- **Détection d'Anomalies (IA)** : Modèle d'apprentissage non supervisé (`Isolation Forest`) pour identifier les cibles minérales atypiques.
- **Filtrage Topographique & Végétal** : Intégration du MNT SRTM (pentes) et du NDVI pour écarter les artéfacts géomorphologiques et la couverture végétale dense.
- **Export SIG & Cartographie** : Génération de cartes interactives (Folium HTML) et d'exports GeoJSON prêts pour QGIS / ArcGIS.

## Installation & Configuration

1. Cloner le projet et installer les dépendances :
```bash
pip install earthengine-api pandas numpy scikit-learn folium