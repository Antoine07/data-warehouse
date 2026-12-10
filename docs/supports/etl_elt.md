---
marp: true
html: true
---

# ETL · Calculer avant le chargement

**Problématique.** L’équipe qui suit la consommation d’eau veut connaître le débit moyen sur toute la période observée. Le CSV indique la minute de chaque relevé et l’index du compteur en litres cumulés. Les intervalles entre les relevés ont des durées différentes.

Pour chaque intervalle, la **durée** est l’écart entre les instants des deux relevés et le **volume consommé** est l’écart entre les deux index. Le débit de l’intervalle est son volume divisé par sa durée, en litres par minute.

Dans un ETL, la transformation a lieu avant le chargement. Ici, pandas calcule les intervalles, puis DuckDB reçoit le résultat.

<figure class="course-diagram prep-flow" aria-label="Ordre des opérations dans un ETL">
  <div class="prep-output"><strong>Extraire</strong><span>Lire le fichier de relevés</span></div>
  <span aria-hidden="true">→</span>
  <div class="prep-output"><strong>Transformer</strong><span>Calculer les intervalles avec pandas</span></div>
  <span aria-hidden="true">→</span>
  <div class="prep-output"><strong>Charger</strong><span>Écrire la table des intervalles</span></div>
</figure>

---

## ELT · Calculer après le chargement

Un ELT extrait les données et charge les relevés d’origine dans une table brute. Une requête SQL lit ensuite cette table pour calculer les intervalles et produit une table de résultats.

<figure class="course-diagram prep-flow" aria-label="Ordre des opérations dans un ELT">
  <div class="prep-output"><strong>Extraire</strong><span>Lire le fichier de relevés</span></div>
  <span aria-hidden="true">→</span>
  <div class="prep-output"><strong>Charger</strong><span>Créer la table brute dans DuckDB</span></div>
  <span aria-hidden="true">→</span>
  <div class="prep-output"><strong>Transformer</strong><span>Calculer les intervalles en SQL</span></div>
</figure>

Conservez un identifiant de lot pour retrouver les relevés qui ont servi au calcul. Si une règle de calcul évolue, vous pouvez repartir du lot brut.

### Comparer deux calculs de débit

| Intervalle de démonstration | Durée | Volume consommé | Débit moyen |
| --- | ---: | ---: | ---: |
| Premier | 2 min | 16 L | 8 L/min |
| Second | 8 min | 24 L | 3 L/min |

Pour <var>n</var> intervalles, notons <var>t</var><sub>i</sub> la durée et <var>d</var><sub>i</sub> le débit de l’intervalle <var>i</var>. Le produit <var>d</var><sub>i</sub> × <var>t</var><sub>i</sub> retrouve son volume.

- **Débit global** · Σ (<var>d</var><sub>i</sub> × <var>t</var><sub>i</sub>) ÷ Σ <var>t</var><sub>i</sub>. C’est le volume total divisé par la durée totale, soit (16 + 24) ÷ (2 + 8) = **4 L/min**. L’intervalle de 8 minutes pèse quatre fois plus que celui de 2 minutes.
- **Moyenne arithmétique des débits** · Σ <var>d</var><sub>i</sub> ÷ <var>n</var>. Elle compte chaque intervalle une fois, soit (8 + 3) ÷ 2 = **5,5 L/min**.

Dans les sommes, Σ signifie qu’on additionne les valeurs de tous les intervalles. Avec des durées égales, les deux calculs donnent le même résultat.

---

## Exercice — Repérer les étapes d’un pipeline

[Énoncé de l’exercice](../../sandbox/exercices/etl_compteur/README.md)
