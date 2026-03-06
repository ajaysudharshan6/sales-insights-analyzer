from scripts.database import load_to_database
from scripts.analysis import analyze_sales_from_db

if __name__ == "__main__":
    # Step 1: Load CSV → SQLite
    load_to_database("data/raw_sales.csv")

    # Step 2: Analyze from database
    analyze_sales_from_db()