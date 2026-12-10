---
marp: true
html: true
---

# Des données sources à la décision

Une question métier détermine quelles données réunir et quels indicateurs préparer. Le pipeline collecte les données d’origine et applique les règles qui les rendent comparables.

<figure class="course-diagram warehouse-flow" aria-labelledby="introduction-flux">
  <div class="introduction-flow">
    <div class="diagram-node"><strong>Sources</strong><span>Bases SQL, fichiers CSV, API</span></div>
    <span aria-hidden="true">→</span>
    <div class="diagram-node"><strong>Data lake</strong><span>Zone RAW, lots bruts datés</span></div>
    <span aria-hidden="true">→</span>
    <div class="diagram-node warehouse-store"><strong>Data warehouse</strong><span>Données harmonisées et historique structuré</span></div>
    <span aria-hidden="true">→</span>
    <div class="diagram-node"><strong>Data marts</strong><span>Indicateurs préparés par besoin métier</span></div>
    <span aria-hidden="true">→</span>
    <div class="diagram-node"><strong>Tableaux de bord</strong><span>Filtres et comparaisons pour décider</span></div>
  </div>
  <figcaption id="introduction-flux">La zone RAW peut aussi être aménagée dans la base de traitement. Un data mart peut être une vue ou une table de l’entrepôt.</figcaption>
</figure>

---

## Les termes à repérer

<dl class="course-concepts">
  <div>
    <dt>OLTP et OLAP</dt>
    <dd>L’OLTP enregistre les opérations courantes. L’OLAP sert aux analyses et aux agrégations.</dd>
  </div>
  <div>
    <dt>RAW et staging</dt>
    <dd>RAW garde les valeurs reçues. Le staging prépare les formats et contrôle la qualité.</dd>
  </div>
  <div>
    <dt>ETL et ELT</dt>
    <dd>ETL signifie extraire, transformer, charger. ELT signifie extraire, charger, transformer.</dd>
  </div>
  <div>
    <dt>Grain, faits et dimensions</dt>
    <dd>Le grain définit ce que représente une ligne. Les faits portent des mesures et les dimensions donnent les axes d’analyse.</dd>
  </div>
  <div>
    <dt>Historique</dt>
    <dd>Les dates des événements et les versions utiles permettent de reconstituer une situation passée.</dd>
  </div>
  <div>
    <dt>Tests et orchestration</dt>
    <dd>Les tests vérifient les données et les résultats. L’orchestration enchaîne les étapes du traitement.</dd>
  </div>
</dl>

---

## Où s’exécute le traitement ?

L’infrastructure réunit les moyens de stocker, de calculer et de rendre les résultats accessibles. Ces composants peuvent fonctionner sur un poste, sur des serveurs ou dans le cloud.

| Composant | Rôle |
| --- | --- |
| **Stockage de fichiers ou stockage objet** | Conserver les fichiers d’origine et retrouver les lots par source et par date. |
| **Base analytique** | Stocker et interroger les tables de l’entrepôt et les data marts. |
| **Moteur SQL et scripts Python** | Extraire les données, appliquer les règles métier, calculer les indicateurs et lancer les contrôles. |
| **API et interface** | Mettre les résultats à disposition d’une application, puis les présenter dans un tableau de bord. |

Une API peut servir à **collecter** les données à l’entrée du pipeline ou à **diffuser** les résultats en sortie.

---

## Plan du cours

1. **Prendre en main les outils.** Interroger des données avec DuckDB, tester avec Pytest, travailler avec pandas et PostgreSQL, puis repérer les étapes d’un pipeline et lire un schéma en étoile.
2. **Cadrer et modéliser.** Définir la décision à éclairer, les indicateurs, le grain des faits et les dimensions.
3. **Préparer et automatiser.** Nettoyer les sources, contrôler la qualité, tracer les rejets et rendre le pipeline relançable.
4. **Réaliser le TP de synthèse.** Croiser deux CSV et une API, construire l’entrepôt et ses data marts, puis justifier une décision pour chaque équipe.
