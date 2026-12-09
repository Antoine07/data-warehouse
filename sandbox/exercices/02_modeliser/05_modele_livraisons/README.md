# Exercice — Dessiner le modèle et vérifier son grain

**Objectif** — Proposer une étoile exploitable. **Prérequis** — Grain, clé primaire et clé étrangère.

Dessinez le modèle nécessaire pour suivre le coût et les retards par semaine, véhicule et zone. Prévoyez les dates promise et livrée, le lien avec le chauffeur et le traitement des annulations. Pour chaque table, indiquez son grain, sa clé primaire et les clés étrangères. Indiquez combien de lignes peuvent correspondre de chaque côté d’une liaison.

**Livrable et réussite** — Un schéma avec une ligne par livraison et des clés qui permettent de retrouver chaque axe de l’indicateur.

Reprenez le tableau de contrôle du premier chapitre pour les quatre livraisons `L001` à `L004`. Retrouvez dans `data/deliveries.csv` leurs codes chauffeur, véhicule et zone. Pour `L002`, prenez l’export qui correspond à l’heure réelle du tableau de départ. Préparez un tableau des quatre faits avec la tournée, les codes de dimensions, le coût et la ponctualité.

1. Compter les lignes avant et après une jointure vers les zones ou les véhicules. Justifier le nombre attendu par la cardinalité.
2. Reconstituer le coût moyen et la ponctualité de l’extrait à partir des deux tournées. Comparer à la moyenne simple des deux taux de ponctualité.
3. Simuler un doublon de zone au moment d’une jointure. Identifier les lignes et les coûts que le doublon multiplierait, puis écrire le contrôle de clé qui l’empêche.
