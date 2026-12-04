# Exercice — Mesurer la couverture GPS

Reprenez votre tableau d’ouverture. Le GPS fournit **3 200 m pour L001, 4 700 m pour L002 et 8 900 m pour L003**. L004 est annulée.

1. Convertissez chaque distance en kilomètres, puis calculez la distance totale observée par tournée.
2. Pour chaque tournée, divisez le nombre de livraisons ayant une distance valide par le nombre de livraisons effectuées.
3. Ajoutez la distance et la couverture au tableau des coûts et des effectifs. Conservez-le pour vérifier le schéma en étoile.

**À rendre.** Le tableau de référence par tournée et la décision sur l’alerte ci-dessous.

**Objectif** — Détecter une comparaison trompeuse. **Prérequis** — Distance, couverture et choix du dénominateur.

Sur une journée, `T-A` totalise 48 km observés pour 8 livraisons, toutes couvertes. `T-B` totalise 30 km observés pour 10 livraisons, dont 5 seulement ont une trace. Un tableau conseille de revoir `T-A` car `48 / 8 > 30 / 10`.

**Livrable et réussite** — Donner les couvertures, recalculer les deux distances moyennes parmi les livraisons observées et proposer une vérification avant décision.
