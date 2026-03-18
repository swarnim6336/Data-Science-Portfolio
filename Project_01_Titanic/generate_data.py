import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import os

def generate_ecommerce_data(output_path, n_records=10000):
    np.random.seed(42)
    
    # Categories and Products
    categories = {
        'Electronics': ['Smartphone', 'Laptop', 'Headphones', 'Smartwatch', 'Tablet'],
        'Home & Kitchen': ['Blender', 'Coffee Maker', 'Air Fryer', 'Vacuum Cleaners', 'Toaster'],
        'Fashion': ['T-Shirt', 'Jeans', 'Sneakers', 'Watch', 'Handbag'],
        'Beauty': ['Serum', 'Lipstick', 'Moisturizer', 'Perfume', 'Mascara'],
        'Sports': ['Yoga Mat', 'Dumbbells', 'Running Shoes', 'Water Bottle', 'Gym Bag']
    }
    
    cat_list = list(categories.keys())
    
    # Regions
    regions = ['North America', 'Europe', 'Asia-Pacific', 'Latin America', 'Middle East']
    
    # Generate data
    data = []
    start_date = datetime(2024, 1, 1)
    
    for i in range(n_records):
        order_id = f"ORD-{100000 + i}"
        order_date = start_date + timedelta(days=np.random.randint(0, 440))
        customer_id = f"CUST-{np.random.randint(1000, 5000)}"
        
        category = np.random.choice(cat_list)
        product = np.random.choice(categories[category])
        
        # Price and Quantity
        base_price = {
            'Electronics': 300, 'Home & Kitchen': 80, 'Fashion': 40, 'Beauty': 30, 'Sports': 50
        }[category]
        unit_price = round(base_price * np.random.uniform(0.8, 1.5), 2)
        quantity = np.random.randint(1, 4)
        total_value = round(unit_price * quantity, 2)
        
        # Discounts (higher discounts = higher return chance)
        discount = np.random.choice([0, 0.1, 0.2, 0.3], p=[0.5, 0.3, 0.15, 0.05])
        
        # Returns (simulating realistic drivers: high discount products or electronics return more)
        base_return_prob = 0.05
        if discount > 0.15: base_return_prob += 0.1
        if category == 'Fashion': base_return_prob += 0.08
        if category == 'Electronics': base_return_prob += 0.03
        
        is_returned = np.random.random() < base_return_prob
        
        region = np.random.choice(regions)
        payment_method = np.random.choice(['Credit Card', 'PayPal', 'Debit Card', 'Apple Pay'], p=[0.5, 0.2, 0.2, 0.1])
        lead_time_days = np.random.randint(2, 12)
        
        data.append([
            order_id, order_date, customer_id, category, product, 
            unit_price, quantity, total_value, discount, 
            is_returned, region, payment_method, lead_time_days
        ])
        
    df = pd.DataFrame(data, columns=[
        'Order_ID', 'Order_Date', 'Customer_ID', 'Category', 'Product',
        'Unit_Price', 'Quantity', 'Total_Value', 'Discount',
        'Is_Returned', 'Region', 'Payment_Method', 'Lead_Time_Days'
    ])
    
    df.to_csv(output_path, index=False)
    print(f"✅ E-Commerce dataset generated: {output_path} ({n_records} records)")

if __name__ == "__main__":
    os.makedirs(r'C:\Users\eyesi\.gemini\antigravity\scratch\Portfolio\Project_01_ECommerce\data', exist_ok=True)
    generate_ecommerce_data(r'C:\Users\eyesi\.gemini\antigravity\scratch\Portfolio\Project_01_ECommerce\data\global_sales_data.csv')
