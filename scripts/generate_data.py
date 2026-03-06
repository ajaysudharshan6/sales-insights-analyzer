import pandas as pd
import random
from datetime import datetime, timedelta

def generate_sample_data(rows=100, output_path='data/raw_sales.csv'):
    """
    Generates sample sales data for testing
    """
    products = ['Laptop', 'Smartphone', 'Tablet', 'Headphones', 'Office Chair', 'Desk', 'Notebook', 'Pen']
    categories = ['Electronics', 'Electronics', 'Electronics', 'Electronics', 'Furniture', 'Furniture', 'Stationery', 'Stationery']
    regions = ['North', 'South', 'East', 'West']
    
    data = []
    start_date = datetime(2023, 1, 1)
    
    for i in range(rows):
        order_id = 1001 + i
        order_date = start_date + timedelta(days=random.randint(0, 300))
        product_idx = random.randint(0, len(products) - 1)
        product = products[product_idx]
        category = categories[product_idx]
        price = random.randint(100, 50000)
        quantity = random.randint(1, 5)
        customer_id = f'C{random.randint(100, 200)}'
        region = random.choice(regions)
        
        data.append({
            'order_id': order_id,
            'order_date': order_date.strftime('%Y-%m-%d'),
            'product': product,
            'category': category,
            'price': price,
            'quantity': quantity,
            'customer_id': customer_id,
            'region': region
        })
    
    df = pd.DataFrame(data)
    df.to_csv(output_path, index=False)
    print(f"Generated {rows} records and saved to {output_path}")

if __name__ == "__main__":
    generate_sample_data()
