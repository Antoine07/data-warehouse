# Exercice — Prévoir le résultat de la préparation

**Objectif** — Appliquer la normalisation, le choix de version et le fuseau. **Prérequis** — Lecture du CSV de départ.

Travaillez à partir de `data/deliveries.csv`.

1. Retrouvez toutes les lignes de `L002` après normalisation de `livraison_id`. Comparez leurs `exporte_a`, choisissez la version à retenir, puis calculez le retard en minutes avec `promise_a` et `livree_a` sur une même échelle de temps.
2. Pour `L005`, convertissez `livree_a` en heure de Genève. Notez la date locale à retenir pour un regroupement par jour de remise.

**Livrable et réussite** — Deux fiches courtes avec le résultat prévu et les champs qui le justifient.

<details><summary>Indices gradués</summary>

1. Pour `L002`, comparer les horodatages `exporte_a` après normalisation de l’identifiant.
2. Pour `L005`, lire le décalage d’origine avant de convertir l’instant vers `Europe/Zurich`.

</details>
