# Exercice — Dessiner le modèle et vérifier son grain

**Objectif** — Proposer une étoile exploitable. **Prérequis** — Grain, clé primaire et clé étrangère.

Dessiner le modèle nécessaire pour suivre le coût et les retards par semaine, véhicule et zone. Prévoir les dates promise et livrée, le lien avec le chauffeur et le traitement des annulations. Étiqueter chaque clé et sa cardinalité.

**Livrable et réussite** — Un schéma avec une ligne par livraison et des clés qui permettent de retrouver chaque axe de l’indicateur.

Reprendre le tableau de contrôle du premier chapitre. Prévoir une ligne de fait pour chacune des quatre livraisons. Annoter chacune avec sa tournée, ses clés de dimensions, son coût et sa ponctualité.

1. Compter les lignes avant et après une jointure vers les zones ou les véhicules. Justifier le nombre attendu par la cardinalité.
2. Reconstituer le coût moyen et la ponctualité de l’extrait à partir des deux tournées. Comparer à la moyenne simple des deux taux de ponctualité.
3. Simuler un doublon de zone au moment d’une jointure. Identifier les lignes et les coûts que le doublon multiplierait, puis écrire le contrôle de clé qui l’empêche.
