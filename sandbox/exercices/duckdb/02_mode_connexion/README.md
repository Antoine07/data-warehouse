# Exercice — Comparer mémoire et fichier

Dans votre notebook Python, ouvrez deux connexions DuckDB. La première utilise `:memory:` et la seconde le fichier `/atelier/duckdb/persistance.duckdb`.

1. Créez dans chacune une table `exemple` avec une colonne `valeur` et un nombre de votre choix.
2. Fermez les connexions, puis ouvrez une nouvelle connexion du même type pour chacune. Lancez `SHOW TABLES` dans les deux connexions.
3. Relisez la valeur depuis la connexion où la table est disponible. Expliquez ce que chaque mode a conservé.

**À rendre.** Les commandes et les observations après réouverture.
