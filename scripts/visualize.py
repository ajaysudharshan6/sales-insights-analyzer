import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("data/raw_sales.csv")

df["sales_amount"] = df["price"] * df["quantity"]

summary = (
    df.groupby("category")["sales_amount"]
    .sum()
    .reset_index()
)

plt.figure()
sns.barplot(data=summary, x="category", y="sales_amount")
plt.title("Total Sales by Category")
plt.xlabel("Category")
plt.ylabel("Sales Amount")
plt.show()
