import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta
import os

def generate_messy_data(output_path, num_records=1600):
    np.random.seed(42)
    random.seed(42)
    
    # 1. Generate base legitimate data
    start_date = datetime(2023, 1, 1)
    end_date = datetime(2025, 12, 31)
    date_range = (end_date - start_date).days
    
    order_ids = [f"ORD-{10000 + i}" for i in range(num_records)]
    
    categories = ["Electronics", "Furniture", "Office Supplies", "Clothing"]
    products = {
        "Electronics": ["Laptop", "Smartphone", "Tablet", "Monitor"],
        "Furniture": ["Desk", "Chair", "Sofa", "Table"],
        "Office Supplies": ["Paper", "Pens", "Stapler", "Binders"],
        "Clothing": ["T-Shirt", "Jeans", "Jacket", "Sweater"]
    }
    
    regions = ["North", "South", "East", "West"]
    customer_types = ["New", "Returning"]
    payment_methods = ["Credit Card", "Debit Card", "PayPal", "Bank Transfer"]
    
    data = []
    
    for i in range(num_records):
        order_date = start_date + timedelta(days=random.randint(0, date_range))
        customer_id = f"CUST-{random.randint(1000, 2000)}"
        customer_name = f"Customer_{random.randint(1000, 2000)}"
        
        category = random.choice(categories)
        product = random.choice(products[category])
        region = random.choice(regions)
        
        quantity = random.randint(1, 20)
        unit_price = round(random.uniform(10.0, 1500.0), 2)
        discount = round(random.uniform(0.0, 30.0), 2) # 0 to 30%
        
        sales = round((quantity * unit_price) * (1 - discount/100), 2)
        
        cust_type = random.choice(customer_types)
        pay_method = random.choice(payment_methods)
        
        data.append({
            "OrderID": order_ids[i],
            "OrderDate": order_date.strftime("%Y-%m-%d"),
            "CustomerID": customer_id,
            "CustomerName": customer_name,
            "ProductCategory": category,
            "Product": product,
            "Region": region,
            "Quantity": quantity,
            "UnitPrice": unit_price,
            "Discount": discount,
            "Sales": sales,
            "CustomerType": cust_type,
            "PaymentMethod": pay_method
        })
        
    df = pd.DataFrame(data)
    
    # 2. Inject Data Quality Issues
    
    # a. Missing values
    for col in ["Region", "Discount", "CustomerType", "PaymentMethod"]:
        mask = np.random.rand(len(df)) < 0.05 # 5% missing
        df.loc[mask, col] = np.nan
        
    # b. Duplicate rows
    duplicates = df.sample(n=50, random_state=1)
    df = pd.concat([df, duplicates], ignore_index=True)
    
    # c. Duplicate OrderIDs (different transactions, same ID accidentally)
    dup_ids = df.sample(n=20, random_state=2).index
    df.loc[dup_ids, "OrderID"] = "ORD-99999"
    
    # d. Inconsistent capitalization & spaces
    df['Region'] = df['Region'].replace({
        "North": random.choice(["North", "north", " NORTH ", "North "]),
        "South": random.choice(["South", "SOUTH", "south ", " South"]),
        "East": random.choice(["East", "EAST", " east", "East "]),
        "West": random.choice(["West", "west", "WEST "])
    })
    
    df['ProductCategory'] = df['ProductCategory'].replace({
        "Electronics": random.choice(["Electronics", "electronics", " ELECTRONICS"]),
        "Furniture": random.choice(["Furniture", "FURNITURE", "furniture "])
    })
    
    df['PaymentMethod'] = df['PaymentMethod'].replace({
        "Credit Card": random.choice(["Credit Card", "credit card", "CreditCard", "CC"]),
        "PayPal": random.choice(["PayPal", "paypal", "Paypal"])
    })
    
    df['CustomerType'] = df['CustomerType'].replace({
        "New": random.choice(["New", "new", "NEW CUSTOMER"]),
        "Returning": random.choice(["Returning", "returning"])
    })
    
    # e. Invalid dates and formats
    bad_dates_idx = df.sample(n=30, random_state=3).index
    for idx in bad_dates_idx:
        choice = random.randint(1,3)
        if choice == 1:
            df.loc[idx, "OrderDate"] = "2024/15/30" # Invalid month
        elif choice == 2:
            df.loc[idx, "OrderDate"] = "31-12-2023" # DD-MM-YYYY format
        else:
            df.loc[idx, "OrderDate"] = "Not a date"
            
    # f. Numeric stored as string (with symbols)
    str_price_idx = df.sample(n=40, random_state=4).index
    df.loc[str_price_idx, "UnitPrice"] = df.loc[str_price_idx, "UnitPrice"].apply(lambda x: f"${x}")
    
    str_qty_idx = df.sample(n=20, random_state=5).index
    df.loc[str_qty_idx, "Quantity"] = df.loc[str_qty_idx, "Quantity"].apply(lambda x: f"{x} units")
    
    str_disc_idx = df.sample(n=30, random_state=6).index
    df.loc[str_disc_idx, "Discount"] = df.loc[str_disc_idx, "Discount"].apply(lambda x: f"{x}%" if pd.notnull(x) else x)
    
    # g. Invalid numeric values & Impossible business values
    df.loc[df.sample(n=10, random_state=7).index, "Quantity"] = 0
    df.loc[df.sample(n=15, random_state=8).index, "Quantity"] = -5
    df.loc[df.sample(n=10, random_state=9).index, "UnitPrice"] = -100.0
    df.loc[df.sample(n=10, random_state=10).index, "Discount"] = -10.0
    df.loc[df.sample(n=5, random_state=11).index, "Discount"] = 150.0 # > 100%
    
    # h. Outliers
    outlier_idx = df.sample(n=15, random_state=12).index
    df.loc[outlier_idx, "Quantity"] = df.loc[outlier_idx, "Quantity"].apply(lambda x: 5000 if isinstance(x, (int, float)) else x)
    df.loc[outlier_idx, "UnitPrice"] = 99999.99
    
    # Create directory if it doesn't exist
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    # Save
    df.to_csv(output_path, index=False)
    print(f"Generated {len(df)} records of messy data at {output_path}")

if __name__ == "__main__":
    generate_messy_data("data/raw/messy_sales_data.csv")
