#!/usr/bin/env python3
"""
Sample Retail Store Historical Sales Data Generator.
This creates realistic retail sales data for testing predictions.
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import json
import random

def generate_retail_sales_data(num_days=365, num_products=20):
    """
    Generate realistic retail sales data for PriceSmart stores.
    
    Args:
        num_days: Number of days of historical data
        num_products: Number of products
    
    Returns:
        pandas.DataFrame: Historical sales data
    """
    
    # Set random seed for reproducibility
    np.random.seed(42)
    random.seed(42)
    
    # Generate date range
    end_date = datetime.now()
    start_date = end_date - timedelta(days=num_days)
    dates = pd.date_range(start=start_date, end=end_date, freq='D')
    
    # Store information - Actual PriceSmart locations
    stores = ["PS_SanSalvador_Tutunichapa", "PS_AntiguoCuscatlan_Pepeto", "PS_SantaAna_Centro", "PS_SanMiguel_Norte", "PS_Guatemala_Zona10"]
    store_locations = ["San Salvador, El Salvador", "Antiguo Cuscatlán, El Salvador", "Santa Ana, El Salvador", "San Miguel, El Salvador", "Guatemala City, Guatemala"]
    store_sizes = ["Large", "Medium", "Large", "Medium", "Large"]
    
    # Product information
    products = [f"Product_{i+1:02d}" for i in range(num_products)]
    categories = ["Electronics", "Clothing", "Home", "Sports", "Books", "Beauty", "Toys", "Food"]
    brands = ["BrandA", "BrandB", "BrandC", "BrandD", "BrandE"]
    
    # Generate base data
    data = []
    
    for date in dates:
        for store in stores:
            for product in products:
                # Store characteristics
                store_idx = stores.index(store)
                location = store_locations[store_idx]
                size = store_sizes[store_idx]
                
                # Product characteristics
                product_idx = products.index(product)
                category = categories[product_idx % len(categories)]
                brand = brands[product_idx % len(brands)]
                
                # Base price (varies by category and brand)
                base_price = np.random.uniform(10, 500)
                if category == "Electronics":
                    base_price = np.random.uniform(50, 1000)
                elif category == "Clothing":
                    base_price = np.random.uniform(20, 200)
                elif category == "Food":
                    base_price = np.random.uniform(5, 50)
                
                # Seasonal effects
                month = date.month
                seasonal_multiplier = 1.0
                if month in [11, 12]:  # Holiday season
                    seasonal_multiplier = 1.5
                elif month in [6, 7, 8]:  # Summer
                    seasonal_multiplier = 1.2
                elif month in [1, 2]:  # Post-holiday
                    seasonal_multiplier = 0.7
                
                # Day of week effects
                weekday = date.weekday()
                if weekday < 5:  # Weekday
                    day_multiplier = 1.0
                else:  # Weekend
                    day_multiplier = 1.3
                
                # Store size effects
                size_multiplier = 1.0
                if size == "Large":
                    size_multiplier = 1.4
                elif size == "Small":
                    size_multiplier = 0.6
                
                # Random factors
                random_factor = np.random.uniform(0.7, 1.3)
                
                # Calculate units sold
                base_units = np.random.poisson(5)  # Base units per day
                units_sold = int(base_units * seasonal_multiplier * day_multiplier * size_multiplier * random_factor)
                
                # Calculate revenue
                revenue = units_sold * base_price
                
                # Promotions (random)
                is_promotion = np.random.random() < 0.1  # 10% chance of promotion
                promotion_discount = 0.0
                if is_promotion:
                    promotion_discount = np.random.uniform(0.1, 0.3)  # 10-30% discount
                    revenue = revenue * (1 - promotion_discount)
                
                # Add some missing data (realistic)
                if np.random.random() < 0.02:  # 2% missing data
                    units_sold = None
                    revenue = None
                
                data.append({
                    'date': date.strftime('%Y-%m-%d'),
                    'store_id': store,
                    'store_location': location,
                    'store_size': size,
                    'product_id': product,
                    'product_category': category,
                    'brand': brand,
                    'units_sold': units_sold,
                    'unit_price': round(base_price, 2),
                    'revenue': round(revenue, 2) if revenue else None,
                    'is_promotion': is_promotion,
                    'promotion_discount': round(promotion_discount, 2),
                    'day_of_week': date.strftime('%A'),
                    'month': month,
                    'quarter': f"Q{(month-1)//3 + 1}",
                    'is_weekend': weekday >= 5,
                    'is_holiday_season': month in [11, 12]
                })
    
    return pd.DataFrame(data)

def create_prediction_datasets(df):
    """
    Create datasets for different prediction tasks.
    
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
        'is_holiday_season': 'first'
    }).reset_index()
    
    daily_sales['day_of_week'] = pd.to_datetime(daily_sales['date']).dt.day_name()
    daily_sales['month'] = pd.to_datetime(daily_sales['date']).dt.month
    daily_sales['quarter'] = pd.to_datetime(daily_sales['date']).dt.quarter
    
    datasets['daily_sales'] = daily_sales
    
    # 2. Product Performance Prediction
    product_performance = df_clean.groupby(['product_id', 'product_category', 'brand']).agg({
        'units_sold': ['sum', 'mean', 'std'],
        'revenue': ['sum', 'mean', 'std'],
        'unit_price': 'mean'
    }).reset_index()
    
    # Flatten column names
    product_performance.columns = ['product_id', 'product_category', 'brand', 
                                 'total_units', 'avg_units', 'std_units',
                                 'total_revenue', 'avg_revenue', 'std_revenue', 'avg_price']
    
    datasets['product_performance'] = product_performance
    
    # 3. Store Performance Prediction
    store_performance = df_clean.groupby(['store_id', 'store_location', 'store_size']).agg({
        'units_sold': ['sum', 'mean', 'std'],
        'revenue': ['sum', 'mean', 'std']
    }).reset_index()
    
    # Flatten column names
    store_performance.columns = ['store_id', 'store_location', 'store_size',
                                'total_units', 'avg_units', 'std_units',
                                'total_revenue', 'avg_revenue', 'std_revenue']
    
    datasets['store_performance'] = store_performance
    
    # 4. Category Performance
    category_performance = df_clean.groupby(['product_category']).agg({
        'units_sold': ['sum', 'mean', 'std'],
        'revenue': ['sum', 'mean', 'std'],
        'unit_price': 'mean'
    }).reset_index()
    
    # Flatten column names
    category_performance.columns = ['product_category', 'total_units', 'avg_units', 'std_units',
                                   'total_revenue', 'avg_revenue', 'std_revenue', 'avg_price']
    
    datasets['category_performance'] = category_performance
    
    return datasets

def create_sample_predictions():
    """Create sample data for testing predictions."""
    
    print("🏪 **GENERATING PRICESMART SALES DATA**")
    print("=" * 50)
    
    # Generate historical data
    print("📊 Generating historical sales data...")
    df = generate_retail_sales_data(num_days=365, num_products=20)
    print(f"✅ Generated {len(df):,} records")
    
    # Create prediction datasets
    print("🔧 Creating prediction datasets...")
    datasets = create_prediction_datasets(df)
    
    # Save data
    print("💾 Saving data files...")
    
    # Save main dataset
    df.to_csv('retail_sales_historical.csv', index=False)
    print("✅ Saved: retail_sales_historical.csv")
    
    # Save individual datasets
    for name, dataset in datasets.items():
        filename = f'retail_sales_{name}.csv'
        dataset.to_csv(filename, index=False)
        print(f"✅ Saved: {filename}")
    
    # Create sample prediction requests
    print("🎯 Creating sample prediction requests...")
    
    # Sample 1: Daily sales prediction
    sample_daily = datasets['daily_sales'].tail(10).to_dict('records')
    
    # Sample 2: Product performance prediction
    sample_products = datasets['product_performance'].head(5).to_dict('records')
    
    # Sample 3: Store performance prediction
    sample_stores = datasets['store_performance'].head(3).to_dict('records')
    
    # Create prediction payloads
    prediction_samples = {
        'daily_sales_prediction': {
            'description': 'Predict daily sales for next 7 days',
            'sample_data': sample_daily,
            'prediction_payload': {
                'store_id': 'PS_SanSalvador_Tutunichapa',
                'date_range': 'next_7_days',
                'features': ['is_weekend', 'is_holiday_season', 'is_promotion', 'month', 'quarter']
            }
        },
        'product_performance_prediction': {
            'description': 'Predict product performance metrics',
            'sample_data': sample_products,
            'prediction_payload': {
                'product_id': 'Product_01',
                'category': 'Electronics',
                'brand': 'BrandA',
                'features': ['product_category', 'brand', 'avg_price']
            }
        },
        'store_performance_prediction': {
            'description': 'Predict store performance metrics',
            'sample_data': sample_stores,
            'prediction_payload': {
                'store_id': 'PS_SanSalvador_Tutunichapa',
                'location': 'San Salvador, El Salvador',
                'size': 'Large',
                'features': ['store_location', 'store_size']
            }
        }
    }
    
    # Save prediction samples
    with open('retail_prediction_samples.json', 'w') as f:
        json.dump(prediction_samples, f, indent=2, default=str)
    print("✅ Saved: retail_prediction_samples.json")
    
    # Print summary
    print("\n" + "=" * 50)
    print("📈 **PRICESMART DATA SUMMARY:**")
    print(f"📅 Date Range: {df['date'].min()} to {df['date'].max()}")
    print(f"🏪 PriceSmart Stores: {df['store_id'].nunique()}")
    print(f"📍 Store Locations: {', '.join(df['store_location'].unique())}")
    print(f"📦 Products: {df['product_id'].nunique()}")
    print(f"📊 Total Records: {len(df):,}")
    print(f"💰 Total Revenue: ${df['revenue'].sum():,.2f}")
    print(f"📦 Total Units Sold: {df['units_sold'].sum():,}")
    
    print("\n🎯 **PREDICTION TASKS AVAILABLE:**")
    for task, info in prediction_samples.items():
        print(f"• {task}: {info['description']}")
    
    return df, datasets, prediction_samples

def show_usage_examples():
    """Show how to use the data with the SageMaker agent."""
    print("\n" + "=" * 50)
    print("🤖 **USING WITH SAGEMAKER AGENT:**")
    
    print("\n**1. Start the agent:**")
    print("```bash")
    print("python3 main.py")
    print("```")
    
    print("\n**2. Ask prediction questions:**")
    print("You: Predict daily sales for PS_SanSalvador_Tutunichapa for the next 7 days")
    print("You: Analyze product performance for Electronics category")
    print("You: What's the predicted revenue for PS_SanSalvador_Tutunichapa next month?")
    print("You: Classify this product performance data: [100, 150, 200, 120, 180]")
    
    print("\n**3. Use the sample data:**")
    print("```python")
    print("import pandas as pd")
    print("df = pd.read_csv('retail_sales_historical.csv')")
    print("print(df.head())")
    print("```")
    
    print("\n**4. Load prediction samples:**")
    print("```python")
    print("import json")
    print("with open('retail_prediction_samples.json', 'r') as f:")
    print("    samples = json.load(f)")
    print("print(samples['daily_sales_prediction'])")
    print("```")

if __name__ == "__main__":
    # Generate the data
    df, datasets, prediction_samples = create_sample_predictions()
    
    # Show usage examples
    show_usage_examples()
    
    print("\n🎉 **PRICESMART SALES DATA GENERATED SUCCESSFULLY!**")
    print("You can now use this data to test predictions with your SageMaker agent!")
