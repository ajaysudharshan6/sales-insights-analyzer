import sqlite3
import pandas as pd

def load_to_database(csv_path, db_path="data/sales.db"):
    # Read CSV
    df = pd.read_csv(csv_path)

    # Create amount column
    df["amount"] = df["price"] * df["quantity"]

    # Connect to SQLite
    conn = sqlite3.connect(db_path)

    # Load into SQL table
    df.to_sql("sales", conn, if_exists="replace", index=False)

    conn.close()

    print("Data successfully loaded into SQLite database.")
