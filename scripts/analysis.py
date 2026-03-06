import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

def analyze_sales_from_db(db_path="data/sales.db"):
    conn = sqlite3.connect(db_path)

    query = """
        SELECT product, SUM(amount) as total_sales
        FROM sales
        GROUP BY product
    """

    df = pd.read_sql_query(query, conn)
    conn.close()

    print("\nSales by Product (From Database):")
    print(df)

    plt.bar(df["product"], df["total_sales"])
    plt.xlabel("Product")
    plt.ylabel("Total Sales")
    plt.title("Sales by Product (SQL)")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()
