# ============================
# 1. Import necessary libraries
# ============================
import pandas as pd
import seaborn as sns
import numpy as np
import matplotlib.pyplot as plt

# ============================
# 2. Load the dataset
# ============================
# Read the CSV file
data = pd.read_csv(r"C:\Users\hp\Downloads\Python project\Data analysis Home\Learning files\kaggle data grok.csv")

# ============================
# 3. Explore the dataset
# ============================
# Display the first 10 rows
print(data.head(10))

# Display column names
print(data.columns)

# Show total number of rows and columns
print(data.shape)

# General info about dataset (data types, non-null counts, memory usage)
print(data.info())

# Count how many columns
print(len(data.columns.tolist()))

# ============================
# 4. Handle missing values
# ============================
# Create a mapping between City and Postal Code (dropping missing values first)
city_post_map = data.dropna().set_index("City")["Postal Code"].to_dict()

# Fill missing Postal Code values based on the City
data["postal_code"] = data.apply(lambda row: city_post_map.get(row["City"], row["Postal Code"]), axis=1)

print(data[["City", "Postal Code", "postal_code"]].info())

# ============================
# 5. Convert and extract datetime features
# ============================
# Convert 'Order Date' column to datetime format
data["Order Date"] = pd.to_datetime(data["Order Date"], errors="coerce", dayfirst=True)

# Extract Year-Month and Year from Order Date
data["YearMonth"] = data["Order Date"].dt.to_period("M")
data["Year"] = data["Order Date"].dt.year

# ============================
# 6. Analyze Sales by Category
# ============================
# Descriptive statistics of Sales
print(data["Sales"].describe())

# Boxplot of Sales for each Category
sns.boxplot(x=data["Category"], y=data["Sales"], data=data)
plt.show()

# ============================
# 7. Detect Outliers using IQR method
# ============================
def detect_outliers_iqr(series):
    Q1 = np.percentile(series, 25)
    Q3 = np.percentile(series, 75)
    IQR = Q3 - Q1
    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR
    
    return series[(series < lower_bound) | (series > upper_bound)]

outliers_iqr = detect_outliers_iqr(data["Sales"])
print(f"Outliers detected (IQR): {len(outliers_iqr)}")

# ============================
# 8. Top 5 Cities by Quantity and Sales
# ============================
# Count number of orders per city
city_quantity = data[["City","Order ID"]].groupby("City").count().sort_values(by="Order ID", ascending=False).head(5)

# Total sales per city
city_revenue = data[["City","Sales"]].groupby("City").sum().sort_values(by="Sales", ascending=False).head(5)

# Merge quantity and sales for comparison
comparison = pd.merge(city_quantity, city_revenue, how="inner", on="City")
comparison.rename({"Order ID": "quantity"})

# Bar plot - Top 5 cities by quantity
city_quantity.plot(kind="bar", title="Top 5 Cities by Quantity", color="skyblue")
plt.show()

# Bar plot - Top 5 cities by sales
city_revenue.plot(kind="bar", title="Top 5 Cities by Sales", color="orange")
plt.show()

# ============================
# 9. Sales Distribution (Mean and Std)
# ============================
Snp = data["Sales"].to_numpy()

# Mean and standard deviation of Sales
print(np.nanmean(Snp))
print(Snp.std())

# ============================
# 10. Sales over Time
# ============================
# Sum of sales grouped by order date (sorted by date)
print(data[["Order Date", "Sales"]].groupby("Order Date").sum().sort_values(by="Order Date"))
