# Corrigés de référence

Les dossiers et les fichiers reprennent les noms des exercices. Les commentaires indiquent les étapes à vérifier.

## Mise en route

- 01 · Du compteur au débit moyen · `mise_en_route/01_water_meter.py` (enseignant)
- 02 · Trouver le prix qui maximise les recettes · `mise_en_route/02_price_optimization.py` (enseignant)
- 03 · Explorer les ventes · `mise_en_route/03_explore_sales.sql` (enseignant)
- 04 · Repérer les anomalies de l’export · `mise_en_route/04_sales_quality.sql` (enseignant)
- 05 · Calculer le chiffre d’affaires net · `mise_en_route/05_net_revenue.sql` (enseignant)
- 06 · Rapprocher les ventes et le catalogue · `mise_en_route/06_product_catalog.sql` (enseignant)
- 07 · Comparer les catégories · `mise_en_route/07_category_revenue.sql` (enseignant)
- 08 · Tester le pipeline de ventes · `mise_en_route/08_sales_pipeline.py` (enseignant)
- 09 · Construire et interpréter un diagramme de Pareto · [Corrigé](mise_en_route/09_sales_pareto/README.md)

## Support DuckDB

- 01 · Compter chaque vente une fois · [Corrigé](duckdb/01_granularite.md)
- 02 · Comparer mémoire et fichier · [Corrigé](duckdb/02_mode_connexion.md)
- 03 · Profiler les ventes brutes · [Corrigé](duckdb/03_profiler_ventes.md)
- 04 · Créer sales_clean et sales_rejected · [Corrigé](duckdb/04_nettoyer_ventes/README.md)
- 05 · Retrouver les ventes sans fiche produit · [Corrigé](duckdb/05_catalogue.md)
- 06 · Recalculer un montant après réouverture · [Corrigé](duckdb/06_rouvrir_base.md)

## Cadrage métier

- 01 · Compléter le registre · [Corrigé](01_besoin_metier/01_registre.md)
- 02 · Calculer un taux d’annulation · [Corrigé](01_besoin_metier/02_annulations.md)
- 03 · Choisir où conserver chaque donnée · [Corrigé](01_besoin_metier/03_architectures.md)
- 04 · Cadrer la décision du transporteur · [Corrigé](01_besoin_metier/04_fiche_cadrage.md)
- 05 · Mesurer la couverture GPS · [Corrigé](01_besoin_metier/05_couverture.md)
- 06 · Relier les outils à une tâche · [Corrigé](01_besoin_metier/06_outils.md)
- 07 · Lire un référentiel en SQL · [Corrigé](01_besoin_metier/07_zones_sql.md)
- 08 · Définir une comparaison entre zones · [Corrigé](01_besoin_metier/08_comparaison_zones.md)

## Modélisation en étoile

- 01 · Fixer le grain du fait · [Corrigé](02_modeliser/01_grain.md)
- 02 · Choisir où ranger les champs · [Corrigé](02_modeliser/02_champs.md)
- 03 · Reconnaître la contrainte en cause · [Corrigé](02_modeliser/03_contraintes.md)
- 04 · Corriger un coût multiplié après une jointure · [Corrigé](02_modeliser/04_cout_multiplie.md)
- 05 · Dessiner le modèle et vérifier son grain · [Corrigé](02_modeliser/05_modele_livraisons/README.md)

## Préparation des données

- 01 · Choisir où va chaque ligne · [Corrigé](03_preparer_donnees/01_decisions_qualite.md)
- 02 · Mesurer l’effet de la normalisation · [Corrigé](03_preparer_donnees/02_profiler_codes.md)
- 03 · Repérer les distances négatives · [Corrigé](03_preparer_donnees/03_filtrer_trajets.md)
- 04 · Prévoir le résultat de la préparation · [Corrigé](03_preparer_donnees/04_fuseaux_versions.md)
- 05 · Corriger une jointure qui perd des livraisons · [Corrigé](03_preparer_donnees/05_jointure.md)
- 06 · Auditer le lot préparé · [Corrigé](03_preparer_donnees/06_audit/README.md)
- 07 · Contrôler le bilan sur le lot complet · [Corrigé](03_preparer_donnees/07_bilan_complet.md)

## Fil rouge transport et logistique

- 01 · Une avance peut-elle effacer un retard ? · [Corrigé](parcours/01_delivery_delay/README.md)
- 02 · Un grand retard ou deux petits ? · [Corrigé](parcours/02_delay_penalty/README.md)
- 03 · Pourquoi les deux moyennes divergent-elles ? · [Corrigé](parcours/03_weighted_rate/README.md)
- 04 · Conserver une preuve de l’export · [Corrigé](parcours/04_raw_load/README.md)
- 05 · Rendre les valeurs comparables · [Corrigé](parcours/05_normalize/README.md)
- 06 · Quelle version fait foi ? · [Corrigé](parcours/06_latest_export/README.md)
- 07 · Retrouver chaque ligne reçue · [Corrigé](parcours/07_rejects/README.md)
- 08 · Construire une étoile sans multiplier les coûts · [Corrigé](parcours/08_star_schema/README.md)
- 09 · Quelle tournée examiner demain ? · [Corrigé](parcours/09_route_mart/README.md)
- 10 · Combien coûte un kilomètre observé ? · [Corrigé](parcours/10_gps_coverage/README.md)
- 11 · Un total juste suffit-il ? · [Corrigé](parcours/11_pipeline_tests/README.md)
- 12 · Rejouer le bilan du matin · [Corrigé](parcours/12_daily_flow/README.md)

## Ateliers ETL complémentaires

- 01 · Répartir le coût d’une tournée · [Corrigé](etl_exercises/01_cost_allocation.md)
- 02 · Retrouver les coûts validés · [Corrigé](etl_exercises/02_reference_costs.sql)

## Série SQL et pytest

- 01 · Compter les lignes et les valeurs connues · [Corrigé](exercices_duckdb/01_counts.sql)
- 02 · Définir la ponctualité au niveau d’une livraison · [Corrigé](exercices_duckdb/02_punctuality.sql)
- 03 · Comparer les coûts et les effectifs par tournée · [Corrigé](exercices_duckdb/03_routes.sql)
- 04 · Reconstituer le taux global · [Corrigé](exercices_duckdb/04_overall_rate.sql)
- 05 · Retrouver les doublons masqués par le format des codes · [Corrigé](exercices_duckdb/05_duplicates.sql)
- 06 · Distinguer coût invalide et coût nul · [Corrigé](exercices_duckdb/06_costs.sql)
- 07 · Choisir la dernière version et signaler les égalités · [Corrigé](exercices_duckdb/07_versions.sql)
- 08 · Joindre des traces sans perdre de livraison · [Corrigé](exercices_duckdb/08_gps_readings.sql)
- 09 · Mesurer la couverture GPS avant de comparer les distances · [Corrigé](exercices_duckdb/09_coverage.sql)
- 10 · Faire échouer le test sur une erreur de frontière · [Corrigé](exercices_duckdb/10_boundary_cases.py)
- 11 · Tester un dénominateur vide et des volumes inégaux · [Corrigé](exercices_duckdb/11_weighting.py)
- 12 · Rouvrir une base DuckDB et vérifier une relance · [Corrigé](exercices_duckdb/12_persistence.py)
