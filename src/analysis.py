import pandas as pd
import matplotlib.pyplot as plt 

df = pd.read_csv('sales_data.csv')

print(df.isnull().sum())

df = df.drop_duplicates()
df = df.fillna(0)

df['Date'] = pd.to_datetime(df['Date'])

print("\nDataset Preview:")
print(df.head())

# Analysis-1 : Revenue by Country

country_revenue = df.groupby("Country")["Revenue"].sum().sort_values(ascending=False)
print("\nRevenue by country:")
print(country_revenue)

plt.figure(figsize=(12,12))
country_revenue.plot(kind='bar')
plt.title("Revenue by Country")
plt.xlabel("Country")
plt.ylabel("Revenue")
plt.savefig("output/country_revenue.png")
plt.close()

# Analysis-2 : Revenue by Product

category_revenue = df.groupby("Product_Category")["Revenue"].sum()

plt.figure()
category_revenue.plot(kind='pie', autopct='%1.1f%%')
plt.title("Revenue by Category")
plt.ylabel("")
plt.savefig("output/category_revenue.png")
plt.close()

# Analysis-3 : Monthly Revenue Trend

monthly_revenue = df.groupby("Month")["Revenue"].sum()
print("\nMonthly Revenue")
print(monthly_revenue)

plt.figure(figsize=(8,8))
monthly_revenue.plot(marker='o')
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.savefig("output/monthly_revenue.png")
plt.close()

# Analysis-4 : Top 10 Products

top_products = df.groupby("Product")["Revenue"].sum().sort_values(ascending=False).head(10)
print("\nTop Products")
print(top_products)

plt.figure(figsize=(8,6))
top_products.plot(kind='bar')
plt.title("Top 10 Products")
plt.xlabel("Product")
plt.ylabel("Revenue")
plt.savefig("output/top_products.png")
plt.close()

# Analysis-5 : Profit by Category

profit_by_category = df.groupby("Product_Category")["Profit"].sum()

plt.figure(figsize=(10,8))
profit_by_category.plot(kind='bar')
plt.title("Profit by Category")
plt.xlabel("Category")
plt.ylabel("Profit")
plt.savefig("output/profit_analysis.png")
plt.close()

# Analysis-6 : Customer Age group analysis

age_group_sales = df.groupby("Age_Group")["Revenue"].sum()

plt.figure(figsize=(8,6))
age_group_sales.plot(kind='bar')
plt.title("Revenue by Age Group")
plt.xlabel("Age Group")
plt.ylabel("Revenue")
plt.savefig("output/age_group_sales.png")
plt.close()

print("\nCharts saved in output folder")


