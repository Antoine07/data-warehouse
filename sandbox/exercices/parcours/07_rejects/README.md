# Exercice 07 — Retrouver chaque ligne reçue

`07_rejects/task.sql` · `python run.py 07`

La jointure fournie garde les lignes sans trace GPS. Complétez `staging.audit` avec un seul `reason` par ligne. Priorité au motif de version, puis aux anomalies du lot dans cet ordre : promesse inconnue, remise absente pour une livraison effectuée, coût absent ou négatif, chauffeur inconnu, distance négative.

Une ligne admise garde `NULL` comme motif. Comptez les lignes par motif, retrouvez le volume RAW et expliquez les décisions prises pour L004, L006 et L010.

**À rendre.** Le comptage par motif et une explication pour les trois livraisons demandées.

<details><summary>Deux indices si besoin</summary>

1. Un `CASE` retient la première condition vraie.
2. `IS NULL` teste une absence. Une distance inconnue est autorisée.

</details>
