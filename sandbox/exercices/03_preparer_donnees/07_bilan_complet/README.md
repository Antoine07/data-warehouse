# Exercice — Contrôler le bilan sur le lot complet

Reprenez les deux tables `staging` de l’exercice précédent dans PostgreSQL. Comparez le volume du CSV à la somme du lot préparé et des rejets. Distinguez les rejets liés aux versions de ceux liés aux autres anomalies.

Sur `staging.livraisons_preparees`, gardez les livraisons effectuées. Produisez un tableau par `tournee_id` avec l’effectif, le taux de ponctualité, le coût total en CHF et la couverture GPS. Affichez les numérateurs et dénominateurs qui servent aux taux.

Recalculez ces indicateurs pour l’ensemble du lot à partir des effectifs et des coûts. Comparez le retard moyen des livraisons évaluables à celui des seules livraisons en retard, en minutes.

**À rendre.** Les requêtes, le contrôle du volume, le tableau par tournée et le bilan global avec les deux moyennes.
