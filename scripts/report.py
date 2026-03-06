import pandas as pd

df = pd.read_csv("data/raw_sales.csv")

df["sales_amount"] = df["price"] * df["quantity"]

summary = df.groupby("category")["sales_amount"].sum()

with open("reports/summary.txt", "w") as f:
    f.write("Sales Summary Report\n")
    f.write("=====================\n\n")
    for cat, amt in summary.items():
        f.write(f"{cat}: {amt:.2f}\n")

print("Report generated successfully.")
