# Exercices et corrigés de référence

Retrouvez l’énoncé et son corrigé dans l’ordre des cartes du cours.

## DuckDB

1. [Compter chaque vente une fois](duckdb/01_granularite/README.md) · [Corrigé](duckdb/01_granularite/corrige.md)
2. [Comparer mémoire et fichier](duckdb/02_mode_connexion/README.md) · [Corrigé](duckdb/02_mode_connexion/corrige.md)
3. [Profiler les ventes brutes](duckdb/03_profiler_ventes/README.md) · [Corrigé](duckdb/03_profiler_ventes/corrige.md)
4. [Créer sales_clean et sales_rejected](duckdb/04_nettoyer_ventes/README.md) · [Corrigé](duckdb/04_nettoyer_ventes/corrige.md)
5. [Retrouver les ventes sans fiche produit](duckdb/05_catalogue/README.md) · [Corrigé](duckdb/05_catalogue/corrige.md)
6. [Recalculer un montant après réouverture](duckdb/06_rouvrir_base/README.md) · [Corrigé](duckdb/06_rouvrir_base/corrige.md)
7. [Construire et interpréter un diagramme de Pareto](../mise_en_route/09_sales_pareto/README.md) · [Corrigé](../mise_en_route/09_sales_pareto/corrige/README.md)

## Cadrage métier

1. [Compléter le registre](01_besoin_metier/01_registre/README.md) · [Corrigé](01_besoin_metier/01_registre/corrige.md)
2. [Calculer un taux d’annulation](01_besoin_metier/02_annulations/README.md) · [Corrigé](01_besoin_metier/02_annulations/corrige.md)
3. [Choisir où conserver chaque donnée](01_besoin_metier/03_architectures/README.md) · [Corrigé](01_besoin_metier/03_architectures/corrige.md)
4. [Cadrer la décision du transporteur](01_besoin_metier/04_fiche_cadrage/README.md) · [Corrigé](01_besoin_metier/04_fiche_cadrage/corrige.md)
5. [Mesurer la couverture GPS](01_besoin_metier/05_couverture/README.md) · [Corrigé](01_besoin_metier/05_couverture/corrige.md)
6. [Relier les outils à une tâche](01_besoin_metier/06_outils/README.md) · [Corrigé](01_besoin_metier/06_outils/corrige.md)
7. [Lire un référentiel en SQL](01_besoin_metier/07_zones_sql/README.md) · [Corrigé](01_besoin_metier/07_zones_sql/corrige.md)
8. [Définir une comparaison entre zones](01_besoin_metier/08_comparaison_zones/README.md) · [Corrigé](01_besoin_metier/08_comparaison_zones/corrige.md)

## Modélisation en étoile

1. [Fixer le grain du fait](02_modeliser/01_grain/README.md) · [Corrigé](02_modeliser/01_grain/corrige.md)
2. [Choisir où ranger les champs](02_modeliser/02_champs/README.md) · [Corrigé](02_modeliser/02_champs/corrige.md)
3. [Reconnaître la contrainte en cause](02_modeliser/03_contraintes/README.md) · [Corrigé](02_modeliser/03_contraintes/corrige.md)
4. [Corriger un coût multiplié après une jointure](02_modeliser/04_cout_multiplie/README.md) · [Corrigé](02_modeliser/04_cout_multiplie/corrige.md)
5. [Dessiner le modèle et vérifier son grain](02_modeliser/05_modele_livraisons/README.md) · [Corrigé](02_modeliser/05_modele_livraisons/corrige.md)

## Préparation des données

1. [Choisir où va chaque ligne](03_preparer_donnees/01_decisions_qualite/README.md) · [Corrigé](03_preparer_donnees/01_decisions_qualite/corrige.md)
2. [Mesurer l’effet de la normalisation](03_preparer_donnees/02_profiler_codes/README.md) · [Corrigé](03_preparer_donnees/02_profiler_codes/corrige.md)
3. [Repérer les distances négatives](03_preparer_donnees/03_filtrer_trajets/README.md) · [Corrigé](03_preparer_donnees/03_filtrer_trajets/corrige.md)
4. [Prévoir le résultat de la préparation](03_preparer_donnees/04_fuseaux_versions/README.md) · [Corrigé](03_preparer_donnees/04_fuseaux_versions/corrige.md)
5. [Corriger une jointure qui perd des livraisons](03_preparer_donnees/05_jointure/README.md) · [Corrigé](03_preparer_donnees/05_jointure/corrige.md)
6. [Auditer le lot préparé](03_preparer_donnees/06_audit/README.md) · [Corrigé](03_preparer_donnees/06_audit/corrige.md)
7. [Contrôler le bilan sur le lot complet](03_preparer_donnees/07_bilan_complet/README.md) · [Corrigé](03_preparer_donnees/07_bilan_complet/corrige.md)

## Fil rouge transport et logistique

1. [Une avance peut-elle effacer un retard ?](../parcours/01_delivery_delay/README.md) · [Corrigé](../parcours/01_delivery_delay/corrige.md)
2. [Un grand retard ou deux petits ?](../parcours/02_delay_penalty/README.md) · [Corrigé](../parcours/02_delay_penalty/corrige.md)
3. [Pourquoi les deux moyennes divergent-elles ?](../parcours/03_weighted_rate/README.md) · [Corrigé](../parcours/03_weighted_rate/corrige.md)
4. [Conserver une preuve de l’export](../parcours/04_raw_load/README.md) · [Corrigé](../parcours/04_raw_load/corrige.md)
5. [Rendre les valeurs comparables](../parcours/05_normalize/README.md) · [Corrigé](../parcours/05_normalize/corrige.md)
6. [Quelle version fait foi ?](../parcours/06_latest_export/README.md) · [Corrigé](../parcours/06_latest_export/corrige.md)
7. [Retrouver chaque ligne reçue](../parcours/07_rejects/README.md) · [Corrigé](../parcours/07_rejects/corrige.md)
8. [Construire une étoile sans multiplier les coûts](../parcours/08_star_schema/README.md) · [Corrigé](../parcours/08_star_schema/corrige.md)
9. [Quelle tournée examiner demain ?](../parcours/09_route_mart/README.md) · [Corrigé](../parcours/09_route_mart/corrige.md)
10. [Combien coûte un kilomètre observé ?](../parcours/10_gps_coverage/README.md) · [Corrigé](../parcours/10_gps_coverage/corrige.md)
11. [Un total juste suffit-il ?](../parcours/11_pipeline_tests/README.md) · [Corrigé](../parcours/11_pipeline_tests/corrige.md)
12. [Rejouer le bilan du matin](../parcours/12_daily_flow/README.md) · [Corrigé](../parcours/12_daily_flow/corrige.md)

## Série complémentaire

[Exercices SQL et pytest](../exercices_duckdb/README.md) · [Corrigés](../exercices_duckdb/corriges/)
