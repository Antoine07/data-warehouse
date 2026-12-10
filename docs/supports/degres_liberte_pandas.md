---
marp: true
html: true
---

# Calculer les écarts à la moyenne

On observe trois ventes de **8 €, 10 € et 12 €**. Pour mesurer leur dispersion, on commence par calculer leur moyenne.

**Moyenne** = (8 + 10 + 12) ÷ 3 = **10 €**.

On soustrait ensuite cette moyenne à chaque montant.

| Montant | Calcul | Écart à la moyenne |
| ---: | --- | ---: |
| 8 € | 8 − 10 | −2 € |
| 10 € | 10 − 10 | 0 € |
| 12 € | 12 − 10 | +2 € |

La somme des écarts vaut **−2 + 0 + 2 = 0**. Elle vaut toujours zéro quand on utilise la moyenne calculée sur ces mêmes observations.

---

## Retrouver le dernier écart et comprendre n − 1

Masquez le dernier écart du tableau. Les deux premiers valent −2 € et 0 €. Leur somme vaut −2 €. Pour que la somme des trois écarts soit nulle, **le dernier doit valoir +2 €**.

Deux écarts suffisent donc pour connaître les trois. On dit qu’il reste **2 degrés de liberté**. Avec <var>n</var> observations, la somme nulle impose une contrainte aux écarts, ce qui laisse **<var>n</var> − 1 degrés de liberté**.

Pour estimer la variance de la population à partir d’un échantillon, on utilise ce nombre au dénominateur de la **variance corrigée**.

- **Somme des carrés des écarts** · (−2)² + 0² + 2² = 8 €².
- **Variance corrigée** · 8 ÷ 2 = **4 €²**.
- **Écart-type** · √4 = **2 €**.

Avec un échantillon de 30 ventes, le diviseur est **30** pour la moyenne et **29** pour la variance corrigée.

---

## Exercice — Retrouver l’écart manquant

[Énoncé de l’exercice](../../sandbox/exercices/degres_liberte_pandas/00_ecart_manquant/README.md)

---

## Retrouver les calculs avec pandas et `ddof`

`mean()` calcule la moyenne. Pour la variance, `var(ddof=1)` divise la somme des carrés des écarts par **<var>n</var> − 1**. On utilise `ddof=0` et le diviseur **<var>n</var>** quand on veut décrire toutes les valeurs d’un lot. `std()` donne la racine carrée de la variance calculée avec le même `ddof`.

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
| Estimer la variance à partir d’un échantillon · `ddof=1` | 2 | 4 | 2 |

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
