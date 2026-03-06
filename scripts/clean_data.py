import pandas as pd

def clean_sales_data(df):
    """
    Cleans and prepares the sales data
    """
    # Convert date column to datetime
    df['order_date'] = pd.to_datetime(df['order_date'])

    # Create revenue column
    df['revenue'] = df['price'] * df['quantity']

    # Extract year and month
    df['year'] = df['order_date'].dt.year
    df['month'] = df['order_date'].dt.month

    return df
