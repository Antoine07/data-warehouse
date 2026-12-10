---
marp: true
html: true
---

# Choisir le diviseur avec `ddof`

Trois ventes valent **8 €, 10 € et 12 €**. Leur moyenne vaut 10 €. Les écarts **−2 €, 0 € et +2 €** s’additionnent à zéro. Une fois les deux premiers fixés, le dernier est déterminé. Deux degrés de liberté restent disponibles pour estimer la variance.

Dans pandas, `mean()` divise la somme des montants par leur nombre. Pour calculer la **variance**, `var()` divise la somme des carrés des écarts par `n - ddof`. `std()` prend la racine carrée de cette variance.

```python
import pandas as pd

montants = pd.Series([8, 10, 12])
print("Moyenne", montants.mean())
print("Lot complet", montants.var(ddof=0), montants.std(ddof=0))
print("Échantillon", montants.var(ddof=1), montants.std(ddof=1))
```

| But du calcul | Diviseur | Variance (€²) | Écart-type (€) |
| --- | ---: | ---: | ---: |
| Décrire le lot complet · `ddof=0` | 3 | 2,67 | 1,63 |
| Estimer la dispersion à partir d’un échantillon · `ddof=1` | 2 | 4 | 2 |

---

## Calculer l’écart-type par produit

Avec `groupby`, chaque produit a sa propre moyenne et son propre effectif. Pour l’écart-type échantillonnal, le diviseur est **l’effectif du groupe moins un**.

```python
ventes = pd.DataFrame({
    "produit": ["Clavier", "Clavier", "Clavier", "Écran", "Écran", "Casque"],
    "montant": [40, 50, 60, 120, 160, 80],
})

groupes = ventes.groupby("produit")["montant"]
stats = groupes.agg(n="count", moyenne="mean")
stats["degres_liberte"] = stats["n"] - 1
stats["ecart_type"] = groupes.std(ddof=1)
display(stats.round(2))
```

| Produit | Ventes | Moyenne (€) | Degrés de liberté | Écart-type (€) |
| --- | ---: | ---: | ---: | ---: |
| Casque | 1 | 80 | 0 | `NaN` |
| Clavier | 3 | 50 | 2 | 10 |
| Écran | 2 | 140 | 1 | 28,28 |

`count` compte les montants renseignés. Le casque a une seule vente. Son diviseur vaut zéro, donc pandas renvoie `NaN` pour son écart-type échantillonnal.

---

## Exercice — Comparer les écarts-types par produit

[Énoncé de l’exercice](../../sandbox/exercices/degres_liberte_pandas/01_ecart_type/README.md)
