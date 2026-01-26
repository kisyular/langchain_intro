import sqlite3
import random
from datetime import datetime, timedelta

# Create database
conn = sqlite3.connect('sales_data.db')
cursor = conn.cursor()

# Drop table if exists and create fresh
cursor.execute('DROP TABLE IF EXISTS sales')

cursor.execute('''
CREATE TABLE sales (
    sale_id INTEGER PRIMARY KEY AUTOINCREMENT,
    date DATE NOT NULL,
    customer_id INTEGER,
    product_id INTEGER,
    quantity INTEGER,
    unit_price DECIMAL(10, 2),
    revenue DECIMAL(10, 2),
    region VARCHAR(50),
    sales_rep VARCHAR(100)
)
''')

# Helper function to generate dates
def generate_dates(start_date, end_date, num_records):
    start = datetime.strptime(start_date, '%Y-%m-%d')
    end = datetime.strptime(end_date, '%Y-%m-%d')
    delta = end - start
    
    dates = []
    for _ in range(num_records):
        random_days = random.randint(0, delta.days)
        random_date = start + timedelta(days=random_days)
        dates.append(random_date.strftime('%Y-%m-%d'))
    return dates

# Products
products = [
    {'id': 1, 'name': 'Enterprise License', 'price_range': (5000, 15000)},
    {'id': 2, 'name': 'Professional License', 'price_range': (1000, 5000)},
    {'id': 3, 'name': 'Consulting Services', 'price_range': (500, 3000)},
    {'id': 4, 'name': 'Support Package', 'price_range': (200, 1500)},
    {'id': 5, 'name': 'Training Session', 'price_range': (300, 2000)}
]

regions = ['North America', 'Europe', 'Asia Pacific', 'Latin America', 'Middle East']
sales_reps = ['Alice Johnson', 'Bob Smith', 'Carol Martinez', 'David Lee', 'Emma Wilson', 
              'Frank Chen', 'Grace Taylor', 'Henry Brown', 'Iris Garcia', 'Jack Anderson']

# Helper function to insert sales data
def insert_sales_data(dates):
    for date in dates:
        product = random.choice(products)
        quantity = random.randint(1, 5)
        unit_price = random.uniform(product['price_range'][0], product['price_range'][1])
        revenue = quantity * unit_price
        
        cursor.execute('''
        INSERT INTO sales (date, customer_id, product_id, quantity, unit_price, revenue, region, sales_rep)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            date,
            random.randint(1000, 9999),
            product['id'],
            quantity,
            round(unit_price, 2),
            round(revenue, 2),
            random.choice(regions),
            random.choice(sales_reps)
        ))

# Generate data for each quarter
print("Generating sales data...")

# 2023 quarters
insert_sales_data(generate_dates('2023-01-01', '2023-03-31', 700))  # Q1 2023
insert_sales_data(generate_dates('2023-04-01', '2023-06-30', 750))  # Q2 2023
insert_sales_data(generate_dates('2023-07-01', '2023-09-30', 850))  # Q3 2023
insert_sales_data(generate_dates('2023-10-01', '2023-12-31', 900))  # Q4 2023

# 2024 quarters
insert_sales_data(generate_dates('2024-01-01', '2024-03-31', 800))  # Q1 2024
insert_sales_data(generate_dates('2024-04-01', '2024-06-30', 850))  # Q2 2024
insert_sales_data(generate_dates('2024-07-01', '2024-09-30', 950))  # Q3 2024
insert_sales_data(generate_dates('2024-10-01', '2024-12-31', 1000)) # Q4 2024

# Commit and close
conn.commit()

# Quick verification
cursor.execute('SELECT COUNT(*) FROM sales')
print(f"Total records inserted: {cursor.fetchone()[0]}")

cursor.execute('SELECT SUM(revenue) FROM sales WHERE date BETWEEN "2023-07-01" AND "2023-09-30"')
print(f"Q3 2023 Revenue: ${cursor.fetchone()[0]:,.2f}")

cursor.execute('SELECT SUM(revenue) FROM sales WHERE date BETWEEN "2024-07-01" AND "2024-09-30"')
print(f"Q3 2024 Revenue: ${cursor.fetchone()[0]:,.2f}")

conn.close()
print("Database 'sales_data.db' created successfully!")
