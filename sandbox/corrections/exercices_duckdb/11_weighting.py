# Deux cas indépendants pour contrôler le dénominateur.
def test_11_no_observations(db, query):
    db.execute("DELETE FROM registre WHERE statut = 'LIVREE'")
    assert db.execute(query("04_overall_rate.sql")).fetchall() == [(None,)]


def test_11_weighting(db, query):
    # After adding two on-time deliveries to T-B, the overall rate is 4/5.
    db.execute("""
        INSERT INTO registre VALUES
            ('X1', 'T-B', 'LIVREE', '09:00', '09:00', 1.00),
            ('X2', 'T-B', 'LIVREE', '09:00', '08:59', 1.00)
    """)
    assert db.execute(query("04_overall_rate.sql")).fetchall() == [(80,)]
