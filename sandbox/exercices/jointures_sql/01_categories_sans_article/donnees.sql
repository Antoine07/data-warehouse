CREATE OR REPLACE TEMP TABLE posts AS
SELECT * FROM (VALUES
    (1, 'Bienvenue', 10),
    (2, 'Notes de version', NULL)
) AS lignes(id, titre, category_id);

CREATE OR REPLACE TEMP TABLE categories AS
SELECT * FROM (VALUES
    (10, 'Actualités'),
    (20, 'Tutoriels')
) AS lignes(id, nom);
