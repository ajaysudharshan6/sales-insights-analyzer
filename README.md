# Sales Data Analysis Project

## Overview
This project demonstrates a simple data engineering and data analysis pipeline using Python.

The system generates synthetic sales data, processes it using pandas, and visualizes category-wise sales using matplotlib.

## Technologies Used
- Python
- Pandas
- Matplotlib

## Project Workflow

1. Generate synthetic sales data
2. Save data to CSV file
3. Load and analyze sales data
4. Aggregate sales by category
5. Visualize results using a bar chart

## Project Structure

data/
    raw_sales.csv

scripts/
    analysis.py

main.py
generate_data.py
requirements.txt

## How to Run

Install dependencies:

pip install -r requirements.txt

Run the project:

python main.py

## Output

The program generates a bar chart showing sales distribution across categories such as:

- Laptop
- Smartphone
- Desk
- Notebook
- Office Chair
- Pen
- Tablet
- Headphones
