```python
enrichies = livraisons.merge(
    trajets, how="left", on="livraison_id", validate="many_to_one"
)
assert len(enrichies) == 15
assert enrichies.loc[enrichies["livraison_id"].eq("L006"), "distance_m"].isna().all()
```

La jointure conserve les 15 entrées du dispatch. La distance de `L006` est manquante. En ajoutant volontairement un doublon côté trajets dans une copie du `DataFrame`, `validate` déclenche une erreur avant toute multiplication de lignes.
