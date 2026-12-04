# Tester le pipeline de ventes

Lisez `pipeline.py` et les tests. Prédisez le traitement de V02, V03, V05 et V06. Les fichiers d’intégration sont `data/pipeline_sales.csv` et `data/pipeline_products.csv`.

        Complétez `test_pipeline.py` avec six contrôles. Vérifiez le produit inconnu, la clé catalogue dupliquée, les totaux de catégories, les ventes vides, la conservation des DataFrames sources et la stabilité de deux chargements dans DuckDB.

        **À rendre.** Les six tests et les deux totaux de catégorie.

Depuis ce dossier, lancez `python pipeline.py` et `python -m pytest -q`.
