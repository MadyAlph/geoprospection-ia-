import pandas as pd

# 1. Charger les cibles
cibles = pd.read_csv("cibles_geologiques.csv")

# 2. Calculer un score d'intérêt géologique combiné
# Normalisation et combinaison des indices spectraux
cibles['score_prospection'] = (
 (cibles['Iron_Oxide'] / cibles['Iron_Oxide'].max()) * 0.5 +
 (cibles['Clay_Minerals'] / cibles['Clay_Minerals'].max()) * 0.5
) * 100

# 3. Trier par priorité décroissante
cibles_triees = cibles.sort_values(by='score_prospection', ascending=False)

# 4. Afficher le TOP 10 des meilleures cibles
print("=== TOP 10 DES CIBLES DE PROSPECTION PRIORITAIRES ===")
top_10 = cibles_triees[['longitude', 'latitude', 'Iron_Oxide', 'Clay_Minerals', 'score_prospection']].head(10)
print(top_10.to_string(index=False))

# 5. Sauvegarder le classement complet
cibles_triees.to_csv("cibles_prioritaires_classees.csv", index=False)
print("\nLe classement complet a été sauvegardé dans 'cibles_prioritaires_classees.csv'.")