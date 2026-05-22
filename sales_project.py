import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime, timedelta

# 1. Data Generation
def generate_sales_data(n=5000):
    np.random.seed(42)
    start_date = datetime(2023, 1, 1)
    dates = [start_date + timedelta(days=np.random.randint(0, 500)) for _ in range(n)]
    
    categories = ['Electronics', 'Home Decor', 'Office Supplies', 'Fashion', 'Sports']
    category_list = np.random.choice(categories, n)
    
    products = {
        'Electronics': ['Smartphone', 'Laptop', 'Headphones', 'Tablet'],
        'Home Decor': ['Vase', 'Lamp', 'Wall Art', 'Rug'],
        'Office Supplies': ['Chair', 'Desk', 'Monitor', 'Keyboard'],
        'Fashion': ['T-Shirt', 'Jeans', 'Jacket', 'Shoes'],
        'Sports': ['Basketball', 'Yoga Mat', 'Dumbbells', 'Running Shoes']
    }
    
    product_list = [np.random.choice(products[cat]) for cat in category_list]
    prices = {'Electronics': 800, 'Home Decor': 150, 'Office Supplies': 300, 'Fashion': 100, 'Sports': 120}
    unit_prices = [prices[cat] * np.random.uniform(0.8, 1.2) for cat in category_list]
    quantities = np.random.randint(1, 5, n)
    total_sales = np.array(unit_prices) * quantities
    
    regions = ['North America', 'Europe', 'Asia-Pacific', 'Latin America']
    region_list = np.random.choice(regions, n)
    
    df = pd.DataFrame({
        'OrderDate': dates,
        'Category': category_list,
        'Product': product_list,
        'UnitPrice': np.round(unit_prices, 2),
        'Quantity': quantities,
        'TotalSales': np.round(total_sales, 2),
        'Region': region_list
    })
    return df

df = generate_sales_data()
df.to_csv('/home/ubuntu/mastery_projects/sales_dashboard/sales_data.csv', index=False)

# 2. Analysis & Visualization
plt.style.use('ggplot')

# Top Categories by Sales
plt.figure(figsize=(10, 6))
cat_sales = df.groupby('Category')['TotalSales'].sum().sort_values(ascending=False)
sns.barplot(x=cat_sales.index, y=cat_sales.values, palette='viridis')
plt.title('Total Sales by Category')
plt.ylabel('Revenue ($)')
plt.savefig('/home/ubuntu/mastery_projects/sales_dashboard/sales_by_category.png')

# Sales Trend over Time
df['MonthYear'] = df['OrderDate'].dt.to_period('M')
monthly_sales = df.groupby('MonthYear')['TotalSales'].sum()
plt.figure(figsize=(12, 6))
monthly_sales.plot(kind='line', marker='o', color='b')
plt.title('Monthly Sales Trend (2023-2024)')
plt.ylabel('Revenue ($)')
plt.grid(True)
plt.savefig('/home/ubuntu/mastery_projects/sales_dashboard/sales_trend.png')

# Regional Performance
plt.figure(figsize=(8, 8))
region_sales = df.groupby('Region')['TotalSales'].sum()
plt.pie(region_sales, labels=region_sales.index, autopct='%1.1f%%', startangle=140, colors=sns.color_palette('pastel'))
plt.title('Sales Distribution by Region')
plt.savefig('/home/ubuntu/mastery_projects/sales_dashboard/regional_distribution.png')

print("Sales Project Completed. Files generated.")
