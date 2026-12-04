def build(db):
    sample = db.sql("FROM staging.sample").df()
    # Ajoutez la pénalité simulée.
    db.sql("CREATE OR REPLACE TABLE staging.scored AS FROM sample")
    print(sample)
