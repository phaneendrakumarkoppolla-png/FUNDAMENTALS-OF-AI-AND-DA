import os
import pandas as pd
import numpy as np

# File path
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FILE_PATH = os.path.join(BASE_DIR, "retails_sales_dataset.csv")


# 1. Load the dataset
df = pd.read_csv(FILE_PATH)

print("\n----- ORIGINAL DATASET -----")
print(df.head())


# 2. Inspect dataset structure
print("\n----- DATASET INFORMATION -----")
print(df.info())

print("\n----- DATASET SHAPE -----")
print(df.shape)

print("\n----- COLUMN NAMES -----")
print(df.columns.tolist())

print("\n----- STATISTICAL SUMMARY -----")
print(df.describe())


# 3. Handle missing values
print("\n----- MISSING VALUES BEFORE CLEANING -----")
print(df.isnull().sum())

# Remove extra spaces from column names
df.columns = df.columns.str.strip()

# Convert numeric columns into correct data types
numeric_columns = [
    "Age",
    "Quantity",
    "Price per Unit",
    "Total Amount"
]

for col in numeric_columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# Convert Date into datetime format
df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

# Fill missing numeric values with median
for col in numeric_columns:
    df[col] = df[col].fillna(df[col].median())

# Fill missing categorical values with mode
categorical_columns = [
    "Gender",
    "Product Category",
    "Customer ID"
]

for col in categorical_columns:
    df[col] = df[col].fillna(df[col].mode()[0])

# Remove rows with invalid dates
df = df.dropna(subset=["Date"])

print("\n----- MISSING VALUES AFTER CLEANING -----")
print(df.isnull().sum())


# 4. Handle duplicate records
print("\n----- DUPLICATE RECORDS -----")
print(df.duplicated().sum())

df = df.drop_duplicates()

print("Duplicates removed successfully.")


# 5. Correct data types
print("\n----- CORRECTED DATA TYPES -----")
print(df.dtypes)


# 6. Filter data
print("\n----- SALES ABOVE 100 -----")
filtered_data = df[df["Total Amount"] > 100]
print(filtered_data.head())


# 7. Sort data
print("\n----- SORTED BY TOTAL AMOUNT -----")
sorted_data = df.sort_values(
    by="Total Amount",
    ascending=False
)
print(sorted_data.head())


# 8. Group and aggregate data
print("\n----- CATEGORY-WISE SALES -----")

category_sales = df.groupby("Product Category").agg(
    Total_Sales=("Total Amount", "sum"),
    Average_Sales=("Total Amount", "mean"),
    Total_Quantity=("Quantity", "sum")
)

print(category_sales)


# 9. NumPy vectorised calculation
quantity = df["Quantity"].to_numpy()
price = df["Price per Unit"].to_numpy()

# Vectorised calculation
vectorized_sales = quantity * price

print("\n----- NUMPY VECTORIZED CALCULATION -----")
print(vectorized_sales[:10])


# 10. Equivalent Python loop calculation
loop_sales = []

for i in range(len(quantity)):
    result = quantity[i] * price[i]
    loop_sales.append(result)

print("\n----- PYTHON LOOP CALCULATION -----")
print(loop_sales[:10])


# 11. Compare both calculations
print("\n----- COMPARISON -----")

if np.allclose(vectorized_sales, loop_sales):
    print("Both calculations produce the same result.")
else:
    print("Results are different.")


# 12. Final dataset
print("\n----- FINAL CLEANED DATASET -----")
print(df.head())

print("\nTotal records:", len(df))

# Save cleaned dataset
output_path = os.path.join(BASE_DIR, "cleaned_retail_sales.csv")
df.to_csv(output_path, index=False)

print("\nCleaned dataset saved successfully!")