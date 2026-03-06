import pandas as pd

def generate_insights(df):
    """
    Generate actionable insights from sales data.
    """
    # Ensure 'amount' exists
    if "amount" not in df.columns:
        df["amount"] = df["price"] * df["quantity"]

    insights = {}

    # Total revenue
    insights["total_revenue"] = df["amount"].sum()

    # Average transaction value
    insights["avg_transaction"] = df["amount"].mean()

    # Revenue per product
    revenue_by_product = df.groupby("product")["amount"].sum()
    insights["revenue_by_product"] = revenue_by_product

    # Best & worst product
    insights["best_product"] = revenue_by_product.idxmax()
    insights["worst_product"] = revenue_by_product.idxmin()

    # Contribution percentage
    insights["contribution_percent"] = (revenue_by_product / insights["total_revenue"]) * 100

    return insights
