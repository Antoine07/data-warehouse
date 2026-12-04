# Retrouver les coûts validés

Ouvrez `reference_costs.ipynb`. Comparez les estimations de `data/delivery_manifest.csv` aux écritures de `data/reference_entries.csv`.

Complétez `reconcile_costs.sql`. Pour chaque livraison, retenez la dernière écriture validée. Conservez les livraisons en attente avec un montant et une pièce à `NULL`.

**À rendre.** Le SELECT, le total validé et les sous-totaux par tournée.
