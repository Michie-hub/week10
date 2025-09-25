import pandas as pd

# Load messy data
df = pd.read_csv("sales.csv")

print("Original Data:")
print(df)

# --- Data Cleaning ---

# 1. Handle missing values
# Fill missing Product and Customer with 'Unknown'
df["Product"].fillna("Unknown", inplace=True)
df["Customer"].fillna("Unknown", inplace=True)

# Fill missing Quantity and Price with 0
df["Quantity"].fillna(0, inplace=True)
df["Price"].fillna(0, inplace=True)

# Fill missing Feedback with 'No Feedback'
df["Feedback"].fillna("No Feedback", inplace=True)

# 2. Convert Quantity and Price to numeric
df["Quantity"] = pd.to_numeric(df["Quantity"])
df["Price"] = pd.to_numeric(df["Price"])

# 3. Add a new column: Total = Quantity * Price
df["Total"] = df["Quantity"] * df["Price"]

# 4. Filter and sort: Top sales
top_sales = df.sort_values(by="Total", ascending=False)

# 5. Group by Category
category_summary = df.groupby("Category")["Total"].sum()

print("\nCleaned Data:")
print(df)

print("\nTop Sales:")
print(top_sales[["OrderID","Product","Total"]])

print("\nTotal Sales per Category:")
print(category_summary)
