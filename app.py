
import pandas as pd

# Load the dataset
df = pd.read_csv("data/SampleSuperstore.csv")

# Display basic information
print(df.head())
print("Dataset shape:", df.shape)
print(df.columns)
print("Missing Values:")
print(df.isnull().sum())

print("Duplicate Rows:")
print(df.duplicated().sum())
# Remove duplicate rows
df = df.drop_duplicates()

print("Dataset shape after cleaning:", df.shape)
print("Duplicate rows after cleaning:", df.duplicated().sum())
# Calculate KPIs

total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
total_quantity = df["Quantity"].sum()
avg_discount = df["Discount"].mean()
profit_margin = (total_profit / total_sales) * 100

print("\n--- EXECUTIVE KPIs ---")
print("Total Sales:", round(total_sales, 2))
print("Total Profit:", round(total_profit, 2))
print("Total Quantity:", total_quantity)
print("Average Discount:", round(avg_discount * 100, 2), "%")
print("Profit Margin:", round(profit_margin, 2), "%")