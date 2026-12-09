import duckdb

db = duckdb.connect(":memory:")
db.read_csv("/atelier/data/ventes_etoile.csv").create_view("sales_clean")
db.read_csv("/atelier/data/magasins_etoile.csv").create_view("stores_source")

# Les dimensions reçoivent une ligne par produit, par date ou par magasin.
db.execute("""
    CREATE TABLE dim_product (
        product_id VARCHAR PRIMARY KEY,
        product VARCHAR NOT NULL
    );

    CREATE TABLE dim_date (
        date_id INTEGER PRIMARY KEY,
        sale_date DATE NOT NULL,
        year INTEGER NOT NULL,
        month INTEGER NOT NULL,
        day INTEGER NOT NULL
    );

    CREATE TABLE dim_store (
        store_id VARCHAR PRIMARY KEY,
        store_name VARCHAR NOT NULL
    );

    CREATE TABLE fact_sales (
        sale_id VARCHAR PRIMARY KEY,
        product_id VARCHAR NOT NULL REFERENCES dim_product(product_id),
        date_id INTEGER NOT NULL REFERENCES dim_date(date_id),
        store_id VARCHAR NOT NULL REFERENCES dim_store(store_id),
        quantity INTEGER NOT NULL,
        price DECIMAL(12, 2) NOT NULL,
        discount DECIMAL(5, 4) NOT NULL,
        net_amount DECIMAL(14, 2) NOT NULL
    );
""")

db.sql("SELECT * FROM sales_clean ORDER BY sale_date, sale_id").show()
db.sql("SELECT * FROM stores_source ORDER BY store_id").show()
