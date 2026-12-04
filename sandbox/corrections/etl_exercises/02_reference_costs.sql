-- Limiter le classement aux écritures déjà validées.
WITH latest AS (
    SELECT livraison_id, montant_ct, piece_id
    FROM comptabilite
    WHERE statut = 'VALIDEE'
    QUALIFY ROW_NUMBER() OVER (PARTITION BY livraison_id ORDER BY revision DESC) = 1
)
-- Garder aussi les livraisons dont le coût attend une validation.
SELECT e.livraison_id, e.tournee_id, a.montant_ct AS cout_valide_ct, a.piece_id
FROM exploitation AS e
LEFT JOIN latest AS a USING (livraison_id)
ORDER BY e.livraison_id;
