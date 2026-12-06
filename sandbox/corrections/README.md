# Corrigés de référence

Retrouvez chaque corrigé par le numéro et le nom de son exercice. Quand un corrigé contient plusieurs fichiers, commencez par le `README.md` de son dossier.

## Exercices complémentaires et mini-TP Pareto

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
- 06 · Vérifier la persistance des données après un pipeline ETL · [Corrigé](duckdb/06_rouvrir_base.md)

## Support Pytest et DuckDB

Depuis la racine `/atelier` dans JupyterLab, lancez `python -m pytest -v corrections/pytest_duckdb` pour exécuter les cinq corrigés.

- 01 · Convertir une quantité · [Corrigé](pytest_duckdb/test_01_conversion.py)
- 02 · Remplacer une remise manquante · [Corrigé](pytest_duckdb/test_02_remise_absente.py)
- 03 · Supprimer les doublons · [Corrigé](pytest_duckdb/test_03_doublons.py)
- 04 · Garder les quantités positives · [Corrigé](pytest_duckdb/test_04_quantites_positives.py)
- 05 · Vérifier un mini-ETL · [Corrigé](pytest_duckdb/test_05_mini_etl.py)

## Support pandas et PostgreSQL

Exécutez les corrigés depuis `/atelier`. Le premier charge `atelier_ventes.fact_sales` et le cinquième construit `atelier_ventes.mart_products` pour le calcul du cumul. Pour les graphiques, lancez le fichier depuis un notebook avec `%run`.

- 01 · Nettoyer et charger les ventes · [Corrigé](ventes_postgres/01_nettoyer.py)
- 02 · Comparer deux prix moyens · [Corrigé](ventes_postgres/02_moyennes.py)
- 03 · Mesurer la contribution des produits · [Corrigé](ventes_postgres/03_contributions.py)
- 04 · Repérer les ventes atypiques · [Corrigé](ventes_postgres/04_zscore.py)
- 05 · Construire le data mart des produits · [Corrigé](ventes_postgres/05_data_mart.py)
- 06 · Calculer le chiffre d’affaires cumulé · [Corrigé](ventes_postgres/06_pareto.py)
- 07 · Comparer les coefficients de variation · [Corrigé](ventes_postgres/07_variabilite.py)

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
