# Exercice 01 — Une avance peut-elle effacer un retard ?

`01_delivery_delay/task.py` · `python run.py 01`

Les heures du registre sont exprimées en minutes depuis minuit. Prédisez l’écart de L001 et le retard de L003. L004 est annulée.

Dans pandas, ajoutez `gap_min` (écart signé) et `delay_min` (retard). Conservez les quatre lignes dans `staging.sample`. Montrez qu’une annulation reste distincte d’une remise à l’heure. Comparez la somme des écarts à celle des retards.

**À rendre.** Le tableau des quatre livraisons, la somme des écarts et la somme des retards.

<details><summary>Deux indices si besoin</summary>

1. Soustrayez les colonnes dans le sens réel moins promis.
2. `clip(lower=0)` pose un plancher et conserve les valeurs manquantes.

</details>
