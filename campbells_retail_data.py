#!/usr/bin/env python3
"""
Campbell's Retail Store Historical Sales Data Generator.
This creates realistic retail sales data using Campbell's product portfolio.
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import json
import random

def get_campbells_products():
    """
    Get Campbell's product portfolio with realistic data.
    
    Returns:
        list: List of Campbell's products with details
    """
    
    campbells_products = [
        # Soups
        {"id": "CAMP001", "name": "Campbell's Chicken Noodle Soup", "category": "Soups", "brand": "Campbell's", "base_price": 1.99, "size": "10.75 oz"},
        {"id": "CAMP002", "name": "Campbell's Tomato Soup", "category": "Soups", "brand": "Campbell's", "base_price": 1.79, "size": "10.75 oz"},
        {"id": "CAMP003", "name": "Campbell's Cream of Mushroom Soup", "category": "Soups", "brand": "Campbell's", "base_price": 1.89, "size": "10.75 oz"},
        {"id": "CAMP004", "name": "Campbell's Vegetable Soup", "category": "Soups", "brand": "Campbell's", "base_price": 1.99, "size": "10.75 oz"},
        {"id": "CAMP005", "name": "Campbell's Beef Broth", "category": "Soups", "brand": "Campbell's", "base_price": 2.49, "size": "32 oz"},
        {"id": "CAMP006", "name": "Campbell's Chicken Broth", "category": "Soups", "brand": "Campbell's", "base_price": 2.49, "size": "32 oz"},
        
        # Condensed Soups
        {"id": "CAMP007", "name": "Campbell's Condensed Chicken Noodle", "category": "Condensed Soups", "brand": "Campbell's", "base_price": 1.29, "size": "10.75 oz"},
        {"id": "CAMP008", "name": "Campbell's Condensed Tomato", "category": "Condensed Soups", "brand": "Campbell's", "base_price": 1.29, "size": "10.75 oz"},
        {"id": "CAMP009", "name": "Campbell's Condensed Cream of Chicken", "category": "Condensed Soups", "brand": "Campbell's", "base_price": 1.39, "size": "10.75 oz"},
        {"id": "CAMP010", "name": "Campbell's Condensed Cream of Celery", "category": "Condensed Soups", "brand": "Campbell's", "base_price": 1.39, "size": "10.75 oz"},
        
        # Chunky Soups
        {"id": "CAMP011", "name": "Campbell's Chunky Chicken Noodle", "category": "Chunky Soups", "brand": "Campbell's", "base_price": 2.99, "size": "18.8 oz"},
        {"id": "CAMP012", "name": "Campbell's Chunky Beef with Vegetables", "category": "Chunky Soups", "brand": "Campbell's", "base_price": 3.19, "size": "18.8 oz"},
        {"id": "CAMP013", "name": "Campbell's Chunky Grilled Chicken & Sausage", "category": "Chunky Soups", "brand": "Campbell's", "base_price": 3.29, "size": "18.8 oz"},
        {"id": "CAMP014", "name": "Campbell's Chunky New England Clam Chowder", "category": "Chunky Soups", "brand": "Campbell's", "base_price": 3.49, "size": "18.8 oz"},
        
        # Broths & Stocks
        {"id": "CAMP015", "name": "Campbell's Low Sodium Chicken Broth", "category": "Broths", "brand": "Campbell's", "base_price": 2.79, "size": "32 oz"},
        {"id": "CAMP016", "name": "Campbell's Low Sodium Beef Broth", "category": "Broths", "brand": "Campbell's", "base_price": 2.79, "size": "32 oz"},
        {"id": "CAMP017", "name": "Campbell's Vegetable Broth", "category": "Broths", "brand": "Campbell's", "base_price": 2.69, "size": "32 oz"},
        
        # Pasta Sauces
        {"id": "CAMP018", "name": "Prego Traditional Pasta Sauce", "category": "Pasta Sauces", "brand": "Prego", "base_price": 2.99, "size": "24 oz"},
        {"id": "CAMP019", "name": "Prego Marinara Pasta Sauce", "category": "Pasta Sauces", "brand": "Prego", "base_price": 2.99, "size": "24 oz"},
        {"id": "CAMP020", "name": "Prego Chunky Garden Pasta Sauce", "category": "Pasta Sauces", "brand": "Prego", "base_price": 3.19, "size": "24 oz"},
        
        # V8 Juices
        {"id": "CAMP021", "name": "V8 Original Vegetable Juice", "category": "Beverages", "brand": "V8", "base_price": 3.99, "size": "46 oz"},
        {"id": "CAMP022", "name": "V8 Low Sodium Vegetable Juice", "category": "Beverages", "brand": "V8", "base_price": 3.99, "size": "46 oz"},
        {"id": "CAMP023", "name": "V8 Spicy Hot Vegetable Juice", "category": "Beverages", "brand": "V8", "base_price": 3.99, "size": "46 oz"},
        
        # Snacks
        {"id": "CAMP024", "name": "Goldfish Crackers Original", "category": "Snacks", "brand": "Goldfish", "base_price": 2.49, "size": "6.6 oz"},
        {"id": "CAMP025", "name": "Goldfish Crackers Cheddar", "category": "Snacks", "brand": "Goldfish", "base_price": 2.49, "size": "6.6 oz"},
        {"id": "CAMP026", "name": "Goldfish Crackers Pretzel", "category": "Snacks", "brand": "Goldfish", "base_price": 2.49, "size": "6.6 oz"},
        
        # Frozen Foods
        {"id": "CAMP027", "name": "Campbell's Soup at Hand Chicken Noodle", "category": "Frozen Foods", "brand": "Campbell's", "base_price": 2.99, "size": "10.75 oz"},
        {"id": "CAMP028", "name": "Campbell's Soup at Hand Tomato", "category": "Frozen Foods", "brand": "Campbell's", "base_price": 2.99, "size": "10.75 oz"},
        
        # Organic Products
        {"id": "CAMP029", "name": "Campbell's Organic Chicken Noodle Soup", "category": "Organic", "brand": "Campbell's", "base_price": 3.49, "size": "10.75 oz"},
        {"id": "CAMP030", "name": "Campbell's Organic Tomato Soup", "category": "Organic", "brand": "Campbell's", "base_price": 3.49, "size": "10.75 oz"},
    ]
    
    return campbells_products

def generate_campbells_sales_data(num_days=365, num_stores=5):
    """
    Generate realistic Campbell's sales data.
    
    Args:
        num_days: Number of days of historical data
        num_stores: Number of stores
    
    Returns:
        pandas.DataFrame: Historical sales data
    """
    
    # Set random seed for reproducibility
    np.random.seed(42)
    random.seed(42)
    
    # Get Campbell's products
    products = get_campbells_products()
    
    # Generate date range
    end_date = datetime.now()
    start_date = end_date - timedelta(days=num_days)
    dates = pd.date_range(start=start_date, end=end_date, freq='D')
    
    # Store information
    stores = [f"Store_{i+1}" for i in range(num_stores)]
    store_locations = ["Downtown", "Mall", "Suburb", "Airport", "Outlet"]
    store_sizes = ["Small", "Medium", "Large"]
    
    # Generate base data
    data = []
    
    for date in dates:
        for store in stores:
            for product in products:
                # Store characteristics
                store_idx = stores.index(store)
                location = store_locations[store_idx % len(store_locations)]
                size = store_sizes[store_idx % len(store_sizes)]
                
                # Product characteristics
                product_id = product["id"]
                product_name = product["name"]
                category = product["category"]
                brand = product["brand"]
                base_price = product["base_price"]
                size_info = product["size"]
                
                # Seasonal effects for food products
                month = date.month
                seasonal_multiplier = 1.0
                
                # Winter months (soup season)
                if month in [11, 12, 1, 2]:
                    if category in ["Soups", "Condensed Soups", "Chunky Soups", "Broths"]:
                        seasonal_multiplier = 1.8  # High soup demand in winter
                    elif category in ["Beverages", "Snacks"]:
                        seasonal_multiplier = 0.9  # Lower demand for cold drinks
                
                # Summer months
                elif month in [6, 7, 8]:
                    if category in ["Soups", "Condensed Soups", "Chunky Soups", "Broths"]:
                        seasonal_multiplier = 0.6  # Lower soup demand in summer
                    elif category in ["Beverages", "Snacks"]:
                        seasonal_multiplier = 1.3  # Higher demand for drinks/snacks
                
                # Holiday season effects
                if month in [11, 12]:  # Holiday season
                    seasonal_multiplier *= 1.4  # Overall increase during holidays
                
                # Day of week effects
                weekday = date.weekday()
                if weekday < 5:  # Weekday
                    day_multiplier = 1.0
                else:  # Weekend
                    day_multiplier = 1.2  # Higher weekend sales for food
                
                # Store size effects
                size_multiplier = 1.0
                if size == "Large":
                    size_multiplier = 1.5
                elif size == "Small":
                    size_multiplier = 0.7
                
                # Location effects
                location_multiplier = 1.0
                if location == "Airport":
                    location_multiplier = 1.3  # Higher prices at airports
                elif location == "Outlet":
                    location_multiplier = 0.8  # Lower prices at outlets
                
                # Brand effects
                brand_multiplier = 1.0
                if brand == "Campbell's":
                    brand_multiplier = 1.1  # Campbell's brand premium
                elif brand in ["Prego", "V8", "Goldfish"]:
                    brand_multiplier = 1.05  # Slight premium for other brands
                
                # Random factors
                random_factor = np.random.uniform(0.8, 1.2)
                
                # Calculate units sold
                base_units = np.random.poisson(3)  # Base units per day for food products
                units_sold = int(base_units * seasonal_multiplier * day_multiplier * 
                               size_multiplier * location_multiplier * brand_multiplier * random_factor)
                
                # Calculate revenue
                revenue = units_sold * base_price
                
                # Promotions (more frequent for food products)
                is_promotion = np.random.random() < 0.15  # 15% chance of promotion
                promotion_discount = 0.0
                if is_promotion:
                    promotion_discount = np.random.uniform(0.1, 0.25)  # 10-25% discount
                    revenue = revenue * (1 - promotion_discount)
                
                # Add some missing data (realistic for retail)
                if np.random.random() < 0.01:  # 1% missing data
                    units_sold = None
                    revenue = None
                
                data.append({
                    'date': date.strftime('%Y-%m-%d'),
                    'store_id': store,
                    'store_location': location,
                    'store_size': size,
                    'product_id': product_id,
                    'product_name': product_name,
                    'product_category': category,
                    'brand': brand,
                    'product_size': size_info,
                    'units_sold': units_sold,
                    'unit_price': round(base_price, 2),
                    'revenue': round(revenue, 2) if revenue else None,
                    'is_promotion': is_promotion,
                    'promotion_discount': round(promotion_discount, 2),
                    'day_of_week': date.strftime('%A'),
                    'month': month,
                    'quarter': f"Q{(month-1)//3 + 1}",
                    'is_weekend': weekday >= 5,
                    'is_holiday_season': month in [11, 12],
                    'is_winter_season': month in [11, 12, 1, 2],
                    'is_soup_season': month in [11, 12, 1, 2] and category in ["Soups", "Condensed Soups", "Chunky Soups", "Broths"]
                })
    
    return pd.DataFrame(data)

def create_campbells_prediction_datasets(df):
    """
    Create datasets for different prediction tasks with Campbell's data.
    
    Args:
        df: Historical sales data
    
    Returns:
        dict: Different datasets for various prediction tasks
    """
    
    # Remove missing data for modeling
    df_clean = df.dropna()
    
    datasets = {}
    
    # 1. Daily Sales Prediction
    daily_sales = df_clean.groupby(['date', 'store_id']).agg({
        'units_sold': 'sum',
        'revenue': 'sum',
        'is_promotion': 'any',
        'is_weekend': 'first',
        'is_holiday_season': 'first',
        'is_winter_season': 'first'
    }).reset_index()
    
    daily_sales['day_of_week'] = pd.to_datetime(daily_sales['date']).dt.day_name()
    daily_sales['month'] = pd.to_datetime(daily_sales['date']).dt.month
    daily_sales['quarter'] = pd.to_datetime(daily_sales['date']).dt.quarter
    
    datasets['daily_sales'] = daily_sales
    
    # 2. Product Performance Prediction
    product_performance = df_clean.groupby(['product_id', 'product_name', 'product_category', 'brand']).agg({
        'units_sold': ['sum', 'mean', 'std'],
        'revenue': ['sum', 'mean', 'std'],
        'unit_price': 'mean',
        'is_promotion': 'mean'
    }).reset_index()
    
    # Flatten column names
    product_performance.columns = ['product_id', 'product_name', 'product_category', 'brand',
                                 'total_units', 'avg_units', 'std_units',
                                 'total_revenue', 'avg_revenue', 'std_revenue', 'avg_price', 'promotion_rate']
    
    datasets['product_performance'] = product_performance
    
    # 3. Category Performance
    category_performance = df_clean.groupby(['product_category']).agg({
        'units_sold': ['sum', 'mean', 'std'],
        'revenue': ['sum', 'mean', 'std'],
        'unit_price': 'mean',
        'is_promotion': 'mean'
    }).reset_index()
    
    # Flatten column names
    category_performance.columns = ['product_category', 'total_units', 'avg_units', 'std_units',
                                   'total_revenue', 'avg_revenue', 'std_revenue', 'avg_price', 'promotion_rate']
    
    datasets['category_performance'] = category_performance
    
    # 4. Brand Performance
    brand_performance = df_clean.groupby(['brand']).agg({
        'units_sold': ['sum', 'mean', 'std'],
        'revenue': ['sum', 'mean', 'std'],
        'unit_price': 'mean',
        'is_promotion': 'mean'
    }).reset_index()
    
    # Flatten column names
    brand_performance.columns = ['brand', 'total_units', 'avg_units', 'std_units',
                                'total_revenue', 'avg_revenue', 'std_revenue', 'avg_price', 'promotion_rate']
    
    datasets['brand_performance'] = brand_performance
    
    # 5. Seasonal Analysis
    seasonal_analysis = df_clean.groupby(['month', 'product_category']).agg({
        'units_sold': 'sum',
        'revenue': 'sum',
        'is_soup_season': 'first'
    }).reset_index()
    
    datasets['seasonal_analysis'] = seasonal_analysis
    
    return datasets

def create_campbells_sample_predictions():
    """Create sample data for testing Campbell's predictions."""
    
    print("🥫 **GENERATING CAMPBELL'S RETAIL SALES DATA**")
    print("=" * 60)
    
    # Generate historical data
    print("📊 Generating Campbell's historical sales data...")
    df = generate_campbells_sales_data(num_days=365, num_stores=5)
    print(f"✅ Generated {len(df):,} records")
    
    # Create prediction datasets
    print("🔧 Creating Campbell's prediction datasets...")
    datasets = create_campbells_prediction_datasets(df)
    
    # Save data
    print("💾 Saving Campbell's data files...")
    
    # Save main dataset
    df.to_csv('campbells_sales_historical.csv', index=False)
    print("✅ Saved: campbells_sales_historical.csv")
    
    # Save individual datasets
    for name, dataset in datasets.items():
        filename = f'campbells_sales_{name}.csv'
        dataset.to_csv(filename, index=False)
        print(f"✅ Saved: {filename}")
    
    # Create sample prediction requests
    print("🎯 Creating Campbell's prediction samples...")
    
    # Sample 1: Daily sales prediction
    sample_daily = datasets['daily_sales'].tail(10).to_dict('records')
    
    # Sample 2: Product performance prediction
    sample_products = datasets['product_performance'].head(5).to_dict('records')
    
    # Sample 3: Category performance prediction
    sample_categories = datasets['category_performance'].head(3).to_dict('records')
    
    # Create prediction payloads
    prediction_samples = {
        'daily_sales_prediction': {
            'description': 'Predict daily sales for Campbell\'s products for next 7 days',
            'sample_data': sample_daily,
            'prediction_payload': {
                'store_id': 'Store_1',
                'date_range': 'next_7_days',
                'features': ['is_weekend', 'is_holiday_season', 'is_winter_season', 'is_promotion', 'month', 'quarter']
            }
        },
        'product_performance_prediction': {
            'description': 'Predict Campbell\'s product performance metrics',
            'sample_data': sample_products,
            'prediction_payload': {
                'product_id': 'CAMP001',
                'product_name': 'Campbell\'s Chicken Noodle Soup',
                'category': 'Soups',
                'brand': 'Campbell\'s',
                'features': ['product_category', 'brand', 'avg_price', 'promotion_rate']
            }
        },
        'seasonal_prediction': {
            'description': 'Predict seasonal sales patterns for Campbell\'s products',
            'sample_data': sample_categories,
            'prediction_payload': {
                'category': 'Soups',
                'season': 'winter',
                'features': ['is_soup_season', 'month', 'is_holiday_season']
            }
        }
    }
    
    # Save prediction samples
    with open('campbells_prediction_samples.json', 'w') as f:
        json.dump(prediction_samples, f, indent=2, default=str)
    print("✅ Saved: campbells_prediction_samples.json")
    
    # Print summary
    print("\n" + "=" * 60)
    print("📈 **CAMPBELL'S DATA SUMMARY:**")
    print(f"📅 Date Range: {df['date'].min()} to {df['date'].max()}")
    print(f"🏪 Stores: {df['store_id'].nunique()}")
    print(f"🥫 Products: {df['product_id'].nunique()}")
    print(f"📊 Total Records: {len(df):,}")
    print(f"💰 Total Revenue: ${df['revenue'].sum():,.2f}")
    print(f"📦 Total Units Sold: {df['units_sold'].sum():,}")
    
    print(f"\n🏷️ **BRANDS:** {', '.join(df['brand'].unique())}")
    print(f"📂 **CATEGORIES:** {', '.join(df['product_category'].unique())}")
    
    print("\n🎯 **CAMPBELL'S PREDICTION TASKS:**")
    for task, info in prediction_samples.items():
        print(f"• {task}: {info['description']}")
    
    return df, datasets, prediction_samples

def show_campbells_usage_examples():
    """Show how to use the Campbell's data with the SageMaker agent."""
    print("\n" + "=" * 60)
    print("🤖 **USING CAMPBELL'S DATA WITH SAGEMAKER AGENT:**")
    
    print("\n**1. Start the agent:**")
    print("```bash")
    print("python3 main.py")
    print("```")
    
    print("\n**2. Ask Campbell's prediction questions:**")
    print("You: Predict daily sales for Campbell's Chicken Noodle Soup next week")
    print("You: Analyze seasonal performance for soup products")
    print("You: What's the predicted revenue for Campbell's products in winter?")
    print("You: Classify this Campbell's product data: [100, 150, 200, 120, 180]")
    print("You: Predict which Campbell's products will perform best in Q4")
    
    print("\n**3. Use the sample data:**")
    print("```python")
    print("import pandas as pd")
    print("df = pd.read_csv('campbells_sales_historical.csv')")
    print("print(df.head())")
    print("```")
    
    print("\n**4. Load Campbell's prediction samples:**")
    print("```python")
    print("import json")
    print("with open('campbells_prediction_samples.json', 'r') as f:")
    print("    samples = json.load(f)")
    print("print(samples['daily_sales_prediction'])")
    print("```")

if __name__ == "__main__":
    # Generate the Campbell's data
    df, datasets, prediction_samples = create_campbells_sample_predictions()
    
    # Show usage examples
    show_campbells_usage_examples()
    
    print("\n🎉 **CAMPBELL'S RETAIL SALES DATA GENERATED SUCCESSFULLY!**")
    print("You can now use this data to test predictions with your SageMaker agent!")
