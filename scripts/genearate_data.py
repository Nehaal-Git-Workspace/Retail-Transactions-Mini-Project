
import csv
import random
from datetime import datetime, timedelta
from pathlib import Path

random.seed(42)

# Output file
output_file = Path("data/retail_transactions.csv")
output_file.parent.mkdir(parents=True, exist_ok=True)

# Synthetic master data
products = [
    ("P001", "Laptop", "Electronics", 45000),
    ("P002", "Mobile", "Electronics", 20000),
    ("P003", "Headphones", "Electronics", 2500),
    ("P004", "T-Shirt", "Fashion", 800),
    ("P005", "Jeans", "Fashion", 1800),
    ("P006", "Shoes", "Fashion", 3000),
    ("P007", "Sofa", "Furniture", 25000),
    ("P008", "Chair", "Furniture", 4000),
    ("P009", "Rice Bag", "Grocery", 1200),
    ("P010", "Cooking Oil", "Grocery", 180)
]

regions = ["North", "South", "East", "West", "Central"]

statuses = ["COMPLETED", "PENDING", "CANCELLED"]

start_date = datetime(2025, 1, 1)

headers = [
    "ORDER_ID",
    "CUSTOMER_ID",
    "PRODUCT_ID",
    "PRODUCT_NAME",
    "CATEGORY",
    "QUANTITY",
    "UNIT_PRICE",
    "DISCOUNT",
    "TAX_RATE",
    "REGION",
    "ORDER_STATUS",
    "ORDER_DATE",
    "UPDATED_AT"
]

with open(output_file, "w", newline="", encoding="utf-8") as file:

    writer = csv.writer(file)
    writer.writerow(headers)

    for i in range(1, 100001):

        product = random.choice(products)

        product_id, product_name, category, base_price = product

        order_id = f"ORD{i:07d}"

        customer_id = f"CUST{random.randint(1, 20000):05d}"

        quantity = random.randint(1, 5)

        unit_price = round(
            base_price * random.uniform(0.85, 1.15), 2
        )

        discount = random.choice([0, 5, 10, 15, 20])

        tax_rate = random.choice([0, 5, 12, 18])

        region = random.choice(regions)

        status = random.choice(statuses)

        order_date = start_date + timedelta(
            days=random.randint(0, 364)
        )

        updated_at = order_date + timedelta(
            hours=random.randint(1, 72)
        )

        writer.writerow([
            order_id,
            customer_id,
            product_id,
            product_name,
            category,
            quantity,
            unit_price,
            discount,
            tax_rate,
            region,
            status,
            order_date.strftime("%Y-%m-%d"),
            updated_at.strftime("%Y-%m-%d %H:%M:%S")
        ])

print("Retail data generation completed!")
print("Total transactions: 100000")
print(f"Output file: {output_file}")
