import pandas as pd
import os

# Load dataset
df = pd.read_csv("data/ecommerce_data.csv")

print("Dataset loaded successfully!")
print("Original Shape:", df.shape)

# ---------------------------------
# 1. Check missing values
# ---------------------------------

print("\nMissing Values:")
print(df.isnull().sum())

# Remove rows with missing values
df = df.dropna()

# ---------------------------------
# 2. Remove duplicate records
# ---------------------------------

duplicates = df.duplicated().sum()

print("\nDuplicate Records:", duplicates)

df = df.drop_duplicates()

# ---------------------------------
# 3. Convert order date
# ---------------------------------

df["order_date"] = pd.to_datetime(
    df["order_date"]
)

# ---------------------------------
# 4. Create useful date columns
# ---------------------------------

df["year"] = df["order_date"].dt.year

df["month"] = df["order_date"].dt.month

df["month_name"] = df["order_date"].dt.month_name()

df["quarter"] = (
    "Q" +
    df["order_date"].dt.quarter.astype(str)
)

# ---------------------------------
# 5. Create gross sales
# ---------------------------------

df["gross_sales"] = (
    df["quantity"] *
    df["unit_price"]
)

# ---------------------------------
# 6. Create discount value
# ---------------------------------

df["discount_amount"] = (
    df["gross_sales"] *
    df["discount_percent"] / 100
)

# ---------------------------------
# 7. Calculate final sales
# ---------------------------------

df["total_amount"] = (
    df["gross_sales"] -
    df["discount_amount"]
)

# Round financial columns
df["gross_sales"] = df["gross_sales"].round(2)
df["discount_amount"] = df["discount_amount"].round(2)
df["total_amount"] = df["total_amount"].round(2)

# ---------------------------------
# 8. Sort dataset
# ---------------------------------

df = df.sort_values(
    by="order_date"
)

# ---------------------------------
# 9. Save cleaned dataset
# ---------------------------------

os.makedirs("output", exist_ok=True)

df.to_csv(
    "output/cleaned_ecommerce_data.csv",
    index=False
)

print("\nData cleaning completed successfully!")

print("Cleaned Shape:", df.shape)

print("\nColumns:")
print(df.columns.tolist())

print("\nFirst 5 Rows:")
print(df.head())