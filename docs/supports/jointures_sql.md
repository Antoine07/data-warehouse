---
marp: true
html: true
---

# Relier un article à sa catégorie

La table `posts` contient les articles. La table `categories` contient les catégories. La condition `ON p.category_id = c.id` relie les deux tables par leur clé de rapprochement.

<figure class="course-diagram prep-flow" aria-label="Le code de catégorie de l’article correspond à l’identifiant de la catégorie">
  <div class="prep-output"><strong><code>posts.category_id</code></strong><span>Catégorie indiquée sur l’article</span></div>
  <span aria-hidden="true">→</span>
  <div class="prep-output"><strong><code>categories.id</code></strong><span>Identifiant de la catégorie</span></div>
</figure>

### Articles (`posts`)

| id | titre | category_id |
| --- | --- | --- |
| 101 | Carnet de voyage | 11 |
| 102 | Notes internes | `NULL` |

### Catégories (`categories`)

| id | nom |
| --- | --- |
| 11 | Journal |
| 21 | Conseils |

---

## Choisir les lignes à conserver

Dans la requête, `posts` est à gauche et `categories` est à droite.

| Jointure | Résultat dans cet exemple |
| --- | --- |
| `INNER JOIN` | Une ligne pour **Carnet de voyage**, qui a une catégorie. |
| `LEFT JOIN` | Tous les articles. **Notes internes** reste avec une catégorie à `NULL`. |
| `RIGHT JOIN` | Toutes les catégories. **Conseils** reste avec un article à `NULL`. |

```sql
SELECT p.titre, c.nom AS categorie
FROM posts AS p
LEFT JOIN categories AS c ON p.category_id = c.id
ORDER BY p.id;
```

| titre | categorie |
| --- | --- |
| Carnet de voyage | Journal |
| Notes internes | `NULL` |

---

## Exercice — Trouver les catégories sans article

[Énoncé de l’exercice](../../sandbox/exercices/jointures_sql/01_categories_sans_article/README.md)
