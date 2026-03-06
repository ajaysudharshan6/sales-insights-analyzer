import pandas as pd

def load_sales_data(filepath):
    """
    Loads raw sales data from CSV into a pandas DataFrame
    """
    df = pd.read_csv(filepath)
    return df
