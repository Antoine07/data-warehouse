Dans `build(db)`, ajoutez ce calcul juste avant de créer `staging.scored`.

```python
sample["penalty_chf"] = 0.04 * sample["delay_min"] ** 2
```

Un retard de 10 donne **4 CHF**. Deux retards de 5 donnent **2 CHF** au total. La pénalité de L004 reste à `NULL` dans la table.
