import pandas as pd
import random
from datetime import datetime, timedelta
import os

random.seed(42)

customers = [
    "Bala", "Rahul", "Arjun", "Kiran", "Vijay",
    "Sneha", "Priya", "Divya", "Anjali", "Meena"
]

cities = [
    "Chennai",
    "Hyderabad",
    "Bengaluru",
    "Mumbai",
    "Delhi",
    "Pune"
]

categories = [
    "Electronics",
    "Fashion",
    "Home",
    "Beauty",
    "Sports"
]

products = {
    "Electronics": ["Laptop", "Mobile", "Headphones", "Smartwatch"],
    "Fashion": ["Shirt", "Jeans", "Shoes", "Jacket"],
    "Home": ["Chair", "Table", "Lamp", "Bedsheet"],
    "Beauty": ["Perfume", "Face Wash", "Cream", "Shampoo"],
    "Sports": ["Cricket Bat", "Football", "Gym Gloves", "Yoga Mat"]
}

payment_methods = [
    "UPI",
    "Credit Card",
    "Debit Card",
    "Cash on Delivery"
]

data = []

start_date = datetime(2025, 1, 1)

for order_id in range(1, 2001):

    customer_id = random.randint(1, 500)
    customer_name = random.choice(customers)
    city = random.choice(cities)
    category = random.choice(categories)
    product = random.choice(products[category])

    quantity = random.randint(1, 5)
    unit_price = random.randint(200, 50000)

    discount_percent = random.choice([
        0, 5, 10, 15, 20
    ])

    discount_amount = (
        unit_price
        * quantity
        * discount_percent
        / 100
    )

    total_amount = (
        unit_price * quantity
        - discount_amount
    )

    payment_method = random.choice(payment_methods)

    order_date = start_date + timedelta(
        days=random.randint(0, 364)
    )

    data.append({
        "order_id": order_id,
        "customer_id": customer_id,
        "customer_name": customer_name,
        "city": city,
        "category": category,
        "product": product,
        "quantity": quantity,
        "unit_price": unit_price,
        "discount_percent": discount_percent,
        "discount_amount": round(discount_amount, 2),
        "total_amount": round(total_amount, 2),
        "payment_method": payment_method,
        "order_date": order_date.strftime("%Y-%m-%d")
    })

df = pd.DataFrame(data)

os.makedirs("data", exist_ok=True)

df.to_csv(
    "data/ecommerce_data.csv",
    index=False
)

print("Dataset created successfully!")
print("Total Orders:", len(df))
print()
print(df.head())