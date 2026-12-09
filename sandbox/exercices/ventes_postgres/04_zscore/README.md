# Exercice 04 — Repérer les ventes atypiques

Dans `zscore.py`, reprenez `sale_id` et `net_amount` de `atelier_ventes.fact_sales`. Calculez la moyenne et l’écart-type de population du lot avec `std(ddof=0)`. Ajoutez une colonne `z_score` contenant le score de chaque vente.

1. Ajoutez une colonne booléenne qui indique si `abs(z_score) > 2`. Comparez les scores avant leur arrondi d’affichage.
2. Refaites le repérage avec `abs(z_score) > 1.5`. Affichez la liste des `sale_id` signalés pour chaque seuil.
3. Tracez un point par vente avec le Z-score en ordonnée et les quatre lignes de seuil à −2, +2, −1,5 et +1,5.

**À rendre.** Le script, le tableau des scores, le graphique et les deux listes d’identifiants. Expliquez l’effet du changement de seuil.
