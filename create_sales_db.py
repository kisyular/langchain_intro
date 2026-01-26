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
    sales_rep VARCHAR(100),
    customer_name VARCHAR(100),
    customer_email VARCHAR(100),
    customer_phone VARCHAR(20),
    customer_address VARCHAR(200),
    customer_ssn VARCHAR(11)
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

# PII data for customers
first_names = ['James', 'Mary', 'John', 'Patricia', 'Robert', 'Jennifer', 'Michael', 'Linda', 
               'William', 'Elizabeth', 'David', 'Barbara', 'Richard', 'Susan', 'Joseph', 'Jessica',
               'Thomas', 'Sarah', 'Charles', 'Karen', 'Christopher', 'Nancy', 'Daniel', 'Lisa']

last_names = ['Smith', 'Johnson', 'Williams', 'Brown', 'Jones', 'Garcia', 'Miller', 'Davis',
              'Rodriguez', 'Martinez', 'Hernandez', 'Lopez', 'Gonzalez', 'Wilson', 'Anderson',
              'Thomas', 'Taylor', 'Moore', 'Jackson', 'Martin', 'Lee', 'Thompson', 'White']

street_names = ['Main St', 'Oak Ave', 'Maple Dr', 'Cedar Ln', 'Elm St', 'Pine Rd', 'Washington Blvd',
                'Park Ave', 'Lake Dr', 'River Rd', 'Hill St', 'Valley View', 'Sunset Blvd']

cities = ['New York', 'Los Angeles', 'Chicago', 'Houston', 'Phoenix', 'Philadelphia', 'San Antonio',
          'San Diego', 'Dallas', 'San Jose', 'Austin', 'Jacksonville', 'Fort Worth', 'Columbus']

states = ['NY', 'CA', 'IL', 'TX', 'AZ', 'PA', 'FL', 'OH', 'NC', 'GA', 'MI', 'WA', 'MA', 'CO']

# Helper function to generate PII
def generate_customer_pii():
    first = random.choice(first_names)
    last = random.choice(last_names)
    name = f"{first} {last}"
    email = f"{first.lower()}.{last.lower()}{random.randint(1, 999)}@email.com"
    phone = f"({random.randint(200, 999)}) {random.randint(200, 999)}-{random.randint(1000, 9999)}"
    street = f"{random.randint(100, 9999)} {random.choice(street_names)}"
    city = random.choice(cities)
    state = random.choice(states)
    zipcode = f"{random.randint(10000, 99999)}"
    address = f"{street}, {city}, {state} {zipcode}"
    ssn = f"{random.randint(100, 999)}-{random.randint(10, 99)}-{random.randint(1000, 9999)}"
    
    return name, email, phone, address, ssn

# Helper function to insert sales data
def insert_sales_data(dates):
    for date in dates:
        product = random.choice(products)
        quantity = random.randint(1, 5)
        unit_price = random.uniform(product['price_range'][0], product['price_range'][1])
        revenue = quantity * unit_price
        
        # Generate PII for this customer
        customer_name, customer_email, customer_phone, customer_address, customer_ssn = generate_customer_pii()
        
        cursor.execute('''
        INSERT INTO sales (date, customer_id, product_id, quantity, unit_price, revenue, region, sales_rep,
                          customer_name, customer_email, customer_phone, customer_address, customer_ssn)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            date,
            random.randint(1000, 9999),
            product['id'],
            quantity,
            round(unit_price, 2),
            round(revenue, 2),
            random.choice(regions),
            random.choice(sales_reps),
            customer_name,
            customer_email,
            customer_phone,
            customer_address,
            customer_ssn
        ))

# Generate data - Just 50 rows
print("Generating sales data (50 rows with PII)...")

# Generate 50 sales records across 2023-2024
insert_sales_data(generate_dates('2023-01-01', '2024-12-31', 50))

# Commit and close
conn.commit()

# Quick verification
cursor.execute('SELECT COUNT(*) FROM sales')
print(f"Total records inserted: {cursor.fetchone()[0]}")

cursor.execute('SELECT SUM(revenue) FROM sales')
print(f"Total Revenue: ${cursor.fetchone()[0]:,.2f}")

# Show sample record with PII
cursor.execute('SELECT customer_name, customer_email, customer_phone, revenue FROM sales LIMIT 1')
row = cursor.fetchone()
print(f"\nSample record with PII:")
print(f"  Customer: {row[0]}")
print(f"  Email: {row[1]}")
print(f"  Phone: {row[2]}")
print(f"  Revenue: ${row[3]:,.2f}")

conn.close()
print("Database 'sales_data.db' created successfully!")
