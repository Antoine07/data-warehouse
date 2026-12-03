`fait_livraison` est unique par `livraison_id`. Chaque fait pointe vers un chauffeur, un véhicule, une zone et un jour promis. Le jour livré est facultatif et référence aussi `dim_jour`. Un même jour, chauffeur, véhicule ou zone peut apparaître dans plusieurs faits. Le script `sandbox/pratique/modele_etoile.sql` est une réalisation de ce schéma.

Il y a **quatre faits** avec l’annulation. Une jointure vers une dimension conserve ces quatre lignes. Parmi les trois livraisons effectuées, on calcule `(1 + 1) / (2 + 1) = 66,7 %`. La moyenne simple des taux `50 %` et `100 %` donne `75 %` car elle donne le même poids à chaque tournée. Le coût moyen correct vaut `(27,50 + 9,50) / 3 = 12,33 CHF`.

Si la jointure dédouble `Z-GE-C`, les deux faits de `T-A` seraient répétés. Le nombre de faits passerait à **six** et le coût des livraisons effectuées à **64,50 CHF**. L’unicité de `zone_sk` dans la dimension et de `zone_id` lors de la recherche du code métier protège le grain.
