import pandas as pd
import os

# Load cleaned dataset
df = pd.read_csv(
    "output/cleaned_ecommerce_data.csv"
)

df["order_date"] = pd.to_datetime(
    df["order_date"]
)

print("Dataset loaded successfully!")

# ---------------------------------
# 1. Overall KPIs
# ---------------------------------

total_revenue = df["total_amount"].sum()

total_orders = df["order_id"].nunique()

total_customers = df["customer_id"].nunique()

total_products_sold = df["quantity"].sum()

average_order_value = (
    total_revenue / total_orders
)

print("\n----- BUSINESS KPIs -----")

print(
    "Total Revenue:",
    round(total_revenue, 2)
)

print(
    "Total Orders:",
    total_orders
)

print(
    "Total Customers:",
    total_customers
)

print(
    "Products Sold:",
    total_products_sold
)

print(
    "Average Order Value:",
    round(average_order_value, 2)
)

# ---------------------------------
# 2. Sales by Category
# ---------------------------------

category_sales = (
    df.groupby("category")["total_amount"]
    .sum()
    .sort_values(ascending=False)
    .reset_index()
)

category_sales.columns = [
    "category",
    "revenue"
]

print("\n----- CATEGORY SALES -----")
print(category_sales)

# ---------------------------------
# 3. Sales by City
# ---------------------------------

city_sales = (
    df.groupby("city")["total_amount"]
    .sum()
    .sort_values(ascending=False)
    .reset_index()
)

city_sales.columns = [
    "city",
    "revenue"
]

print("\n----- CITY SALES -----")
print(city_sales)

# ---------------------------------
# 4. Product Performance
# ---------------------------------

product_sales = (
    df.groupby("product")
    .agg(
        revenue=("total_amount", "sum"),
        quantity_sold=("quantity", "sum")
    )
    .sort_values(
        "revenue",
        ascending=False
    )
    .reset_index()
)

print("\n----- TOP PRODUCTS -----")
print(product_sales.head(10))

# ---------------------------------
# 5. Monthly Sales
# ---------------------------------

monthly_sales = (
    df.groupby(
        ["year", "month", "month_name"]
    )["total_amount"]
    .sum()
    .reset_index()
)

monthly_sales = monthly_sales.sort_values(
    ["year", "month"]
)

monthly_sales.rename(
    columns={
        "total_amount": "revenue"
    },
    inplace=True
)

print("\n----- MONTHLY SALES -----")
print(monthly_sales)

# ---------------------------------
# 6. Payment Method Analysis
# ---------------------------------

payment_analysis = (
    df.groupby("payment_method")
    .agg(
        orders=("order_id", "nunique"),
        revenue=("total_amount", "sum")
    )
    .sort_values(
        "revenue",
        ascending=False
    )
    .reset_index()
)

print("\n----- PAYMENT METHODS -----")
print(payment_analysis)

# ---------------------------------
# 7. Customer Analysis
# ---------------------------------

customer_analysis = (
    df.groupby("customer_id")
    .agg(
        total_orders=("order_id", "nunique"),
        total_spent=("total_amount", "sum")
    )
    .sort_values(
        "total_spent",
        ascending=False
    )
    .reset_index()
)

print("\n----- TOP CUSTOMERS -----")
print(customer_analysis.head(10))

# ---------------------------------
# 8. Save analysis files
# ---------------------------------

os.makedirs(
    "output/analysis",
    exist_ok=True
)

category_sales.to_csv(
    "output/analysis/category_sales.csv",
    index=False
)

city_sales.to_csv(
    "output/analysis/city_sales.csv",
    index=False
)

product_sales.to_csv(
    "output/analysis/product_sales.csv",
    index=False
)

monthly_sales.to_csv(
    "output/analysis/monthly_sales.csv",
    index=False
)

payment_analysis.to_csv(
    "output/analysis/payment_analysis.csv",
    index=False
)

customer_analysis.to_csv(
    "output/analysis/customer_analysis.csv",
    index=False
)

print(
    "\nAnalysis completed successfully!"
)

print(
    "Analysis files saved inside output/analysis/"
)