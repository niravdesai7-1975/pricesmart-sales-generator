#!/usr/bin/env python3
"""
Retail Sales Data Generator - Interactive Demo UI
A Streamlit-based web application to demonstrate the retail sales data generation tool.
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import json
from datetime import datetime, timedelta
import random
import io

# Import the retail sales data generator
from retail_sales_data import generate_retail_sales_data, create_prediction_datasets, create_sample_predictions

def generate_campbells_data(num_days=365, num_stores=5):
    """
    Generate realistic Campbell's soup sales data.
    
    Args:
        num_days: Number of days of historical data
        num_stores: Number of stores
    
    Returns:
        pandas.DataFrame: Campbell's soup sales data
    """
    
    # Set random seed for reproducibility
    np.random.seed(42)
    random.seed(42)
    
    # Generate date range
    end_date = datetime.now()
    start_date = end_date - timedelta(days=num_days)
    dates = pd.date_range(start=start_date, end=end_date, freq='D')
    
    # Store information
    stores = [f"Store_{i+1}" for i in range(num_stores)]
    store_locations = ["Downtown", "Mall", "Suburb", "Airport", "Outlet"]
    store_sizes = ["Small", "Medium", "Large"]
    
    # Campbell's soup products
    campbells_products = [
        "Chicken Noodle Soup",
        "Tomato Soup", 
        "Cream of Mushroom Soup",
        "Vegetable Soup",
        "Beef Noodle Soup",
        "Chicken & Stars Soup",
        "Cream of Chicken Soup",
        "Minestrone Soup",
        "Chicken & Rice Soup",
        "Clam Chowder",
        "Cream of Celery Soup",
        "Chicken Broth",
        "Beef Broth",
        "Vegetable Broth",
        "Chicken Tortilla Soup"
    ]
    
    # Product categories and base prices
    product_info = {
        "Chicken Noodle Soup": {"category": "Classic", "base_price": 2.99, "popularity": 0.9},
        "Tomato Soup": {"category": "Classic", "base_price": 2.49, "popularity": 0.8},
        "Cream of Mushroom Soup": {"category": "Cream", "base_price": 2.79, "popularity": 0.7},
        "Vegetable Soup": {"category": "Healthy", "base_price": 2.89, "popularity": 0.6},
        "Beef Noodle Soup": {"category": "Classic", "base_price": 2.99, "popularity": 0.7},
        "Chicken & Stars Soup": {"category": "Kids", "base_price": 2.79, "popularity": 0.5},
        "Cream of Chicken Soup": {"category": "Cream", "base_price": 2.79, "popularity": 0.6},
        "Minestrone Soup": {"category": "Healthy", "base_price": 2.89, "popularity": 0.4},
        "Chicken & Rice Soup": {"category": "Classic", "base_price": 2.99, "popularity": 0.6},
        "Clam Chowder": {"category": "Premium", "base_price": 3.49, "popularity": 0.3},
        "Cream of Celery Soup": {"category": "Cream", "base_price": 2.79, "popularity": 0.4},
        "Chicken Broth": {"category": "Broth", "base_price": 1.99, "popularity": 0.8},
        "Beef Broth": {"category": "Broth", "base_price": 1.99, "popularity": 0.7},
        "Vegetable Broth": {"category": "Broth", "base_price": 1.99, "popularity": 0.5},
        "Chicken Tortilla Soup": {"category": "Premium", "base_price": 3.29, "popularity": 0.4}
    }
    
    # Generate base data
    data = []
    
    for date in dates:
        for store in stores:
            for product in campbells_products:
                # Store characteristics
                store_idx = stores.index(store)
                location = store_locations[store_idx % len(store_locations)]
                size = store_sizes[store_idx % len(store_sizes)]
                
                # Product characteristics
                product_data = product_info[product]
                category = product_data["category"]
                base_price = product_data["base_price"]
                popularity = product_data["popularity"]
                
                # Seasonal effects (soup is more popular in winter)
                month = date.month
                seasonal_multiplier = 1.0
                if month in [11, 12, 1, 2]:  # Winter months
                    seasonal_multiplier = 1.4
                elif month in [3, 4, 9, 10]:  # Fall/Spring
                    seasonal_multiplier = 1.1
                elif month in [5, 6, 7, 8]:  # Summer
                    seasonal_multiplier = 0.7
                
                # Day of week effects
                weekday = date.weekday()
                if weekday < 5:  # Weekday
                    day_multiplier = 1.0
                else:  # Weekend
                    day_multiplier = 1.2
                
                # Store size effects
                size_multiplier = 1.0
                if size == "Large":
                    size_multiplier = 1.3
                elif size == "Small":
                    size_multiplier = 0.7
                
                # Location effects
                location_multiplier = 1.0
                if location == "Airport":
                    location_multiplier = 0.8  # Less soup at airports
                elif location == "Outlet":
                    location_multiplier = 1.2  # More soup at outlets
                
                # Random factors
                random_factor = np.random.uniform(0.8, 1.2)
                
                # Calculate units sold based on popularity and factors
                base_units = np.random.poisson(3)  # Base units per day
                units_sold = int(base_units * popularity * seasonal_multiplier * day_multiplier * size_multiplier * location_multiplier * random_factor)
                
                # Calculate revenue
                revenue = units_sold * base_price
                
                # Promotions (more frequent for Campbell's)
                is_promotion = np.random.random() < 0.15  # 15% chance of promotion
                promotion_discount = 0.0
                if is_promotion:
                    promotion_discount = np.random.uniform(0.1, 0.25)  # 10-25% discount
                    revenue = revenue * (1 - promotion_discount)
                
                # Add some missing data (realistic)
                if np.random.random() < 0.01:  # 1% missing data
                    units_sold = None
                    revenue = None
                
                data.append({
                    'date': date.strftime('%Y-%m-%d'),
                    'store_id': store,
                    'store_location': location,
                    'store_size': size,
                    'product_name': product,
                    'product_category': category,
                    'brand': 'Campbell\'s',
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
                    'is_winter_season': month in [11, 12, 1, 2]
                })
    
    return pd.DataFrame(data)

def generate_pricesmart_data(num_days=365, num_stores=5):
    """
    Generate realistic PriceSmart warehouse club sales data.
    
    Args:
        num_days: Number of days of historical data
        num_stores: Number of stores
    
    Returns:
        pandas.DataFrame: PriceSmart sales data
    """
    
    # Set random seed for reproducibility
    np.random.seed(42)
    random.seed(42)
    
    # Generate date range
    end_date = datetime.now()
    start_date = end_date - timedelta(days=num_days)
    dates = pd.date_range(start=start_date, end=end_date, freq='D')
    
    # Store information (PriceSmart locations)
    stores = [f"PriceSmart_{i+1}" for i in range(num_stores)]
    store_locations = ["San Diego", "Tijuana", "Guatemala City", "San Salvador", "Tegucigalpa"]
    store_sizes = ["Large", "Extra Large"]  # Warehouse clubs are typically large
    
    # PriceSmart product categories and products
    pricesmart_products = [
        # Electronics & Technology
        "Samsung 55\" Smart TV", "iPhone 15 Pro", "MacBook Air M2", "iPad Pro", "Sony Headphones",
        "Dell Laptop", "Nintendo Switch", "PlayStation 5", "AirPods Pro", "Samsung Galaxy S24",
        
        # Grocery & Food
        "Kirkland Signature Olive Oil", "Organic Quinoa 5lb", "Wild Caught Salmon", "Free Range Chicken",
        "Organic Spinach 2lb", "Greek Yogurt 32oz", "Almond Butter 27oz", "Coconut Oil 54oz",
        "Organic Honey 3lb", "Chia Seeds 2lb",
        
        # Home & Garden
        "Dyson V15 Vacuum", "KitchenAid Mixer", "Instant Pot Duo", "Ninja Blender", "Air Fryer XL",
        "Memory Foam Mattress", "Down Comforter King", "Bamboo Sheets Set", "Robot Vacuum", "Smart Thermostat",
        
        # Health & Beauty
        "Vitamins Multivitamin 500ct", "Protein Powder 5lb", "Omega-3 Supplements", "Collagen Peptides",
        "Probiotics 60ct", "Vitamin D3 1000ct", "Magnesium Glycinate", "Turmeric Curcumin", "Ashwagandha", "Melatonin",
        
        # Automotive & Tools
        "Michelin Tires Set of 4", "Car Battery Group 24F", "Motor Oil 5W-30 6qt", "Jump Starter Pack",
        "Cordless Drill Set", "Tool Chest 26\"", "Work Gloves 12pk", "Safety Glasses 6pk", "Extension Cord 50ft", "Flashlight LED",
        
        # Office & School
        "HP Laser Printer", "Office Chair Ergonomic", "Desk Lamp LED", "Notebooks 12pk", "Pens Bulk 50ct",
        "File Folders 100ct", "Stapler Heavy Duty", "Paper Shredder", "Calculator Scientific", "Whiteboard 4x3",
        
        # Clothing & Apparel
        "Levi's Jeans 501", "Nike Air Max", "Adidas Hoodie", "Under Armour T-Shirt", "North Face Jacket",
        "Polo Ralph Lauren", "Calvin Klein Underwear 6pk", "Socks Athletic 12pk", "Work Boots Steel Toe", "Baseball Cap",
        
        # Sports & Recreation
        "Yoga Mat Premium", "Dumbbells 20lb Set", "Resistance Bands", "Jump Rope", "Water Bottle 32oz",
        "Tennis Racket", "Golf Balls 24pk", "Basketball Official", "Soccer Ball", "Frisbee Disc"
    ]
    
    # Product categories and pricing (warehouse club pricing)
    product_info = {
        # Electronics & Technology
        "Samsung 55\" Smart TV": {"category": "Electronics", "base_price": 599.99, "bulk_factor": 1.0, "membership_tier": "Gold"},
        "iPhone 15 Pro": {"category": "Electronics", "base_price": 999.99, "bulk_factor": 1.0, "membership_tier": "Gold"},
        "MacBook Air M2": {"category": "Electronics", "base_price": 1099.99, "bulk_factor": 1.0, "membership_tier": "Gold"},
        "iPad Pro": {"category": "Electronics", "base_price": 799.99, "bulk_factor": 1.0, "membership_tier": "Gold"},
        "Sony Headphones": {"category": "Electronics", "base_price": 299.99, "bulk_factor": 1.0, "membership_tier": "Silver"},
        "Dell Laptop": {"category": "Electronics", "base_price": 899.99, "bulk_factor": 1.0, "membership_tier": "Gold"},
        "Nintendo Switch": {"category": "Electronics", "base_price": 299.99, "bulk_factor": 1.0, "membership_tier": "Silver"},
        "PlayStation 5": {"category": "Electronics", "base_price": 499.99, "bulk_factor": 1.0, "membership_tier": "Gold"},
        "AirPods Pro": {"category": "Electronics", "base_price": 249.99, "bulk_factor": 1.0, "membership_tier": "Silver"},
        "Samsung Galaxy S24": {"category": "Electronics", "base_price": 799.99, "bulk_factor": 1.0, "membership_tier": "Gold"},
        
        # Grocery & Food
        "Kirkland Signature Olive Oil": {"category": "Grocery", "base_price": 12.99, "bulk_factor": 1.2, "membership_tier": "Basic"},
        "Organic Quinoa 5lb": {"category": "Grocery", "base_price": 15.99, "bulk_factor": 1.3, "membership_tier": "Basic"},
        "Wild Caught Salmon": {"category": "Grocery", "base_price": 24.99, "bulk_factor": 1.1, "membership_tier": "Silver"},
        "Free Range Chicken": {"category": "Grocery", "base_price": 8.99, "bulk_factor": 1.2, "membership_tier": "Basic"},
        "Organic Spinach 2lb": {"category": "Grocery", "base_price": 4.99, "bulk_factor": 1.4, "membership_tier": "Basic"},
        "Greek Yogurt 32oz": {"category": "Grocery", "base_price": 6.99, "bulk_factor": 1.3, "membership_tier": "Basic"},
        "Almond Butter 27oz": {"category": "Grocery", "base_price": 9.99, "bulk_factor": 1.2, "membership_tier": "Basic"},
        "Coconut Oil 54oz": {"category": "Grocery", "base_price": 11.99, "bulk_factor": 1.3, "membership_tier": "Basic"},
        "Organic Honey 3lb": {"category": "Grocery", "base_price": 18.99, "bulk_factor": 1.2, "membership_tier": "Silver"},
        "Chia Seeds 2lb": {"category": "Grocery", "base_price": 12.99, "bulk_factor": 1.4, "membership_tier": "Basic"},
        
        # Home & Garden
        "Dyson V15 Vacuum": {"category": "Home", "base_price": 599.99, "bulk_factor": 1.0, "membership_tier": "Gold"},
        "KitchenAid Mixer": {"category": "Home", "base_price": 299.99, "bulk_factor": 1.0, "membership_tier": "Silver"},
        "Instant Pot Duo": {"category": "Home", "base_price": 89.99, "bulk_factor": 1.0, "membership_tier": "Silver"},
        "Ninja Blender": {"category": "Home", "base_price": 99.99, "bulk_factor": 1.0, "membership_tier": "Silver"},
        "Air Fryer XL": {"category": "Home", "base_price": 79.99, "bulk_factor": 1.0, "membership_tier": "Silver"},
        "Memory Foam Mattress": {"category": "Home", "base_price": 399.99, "bulk_factor": 1.0, "membership_tier": "Gold"},
        "Down Comforter King": {"category": "Home", "base_price": 89.99, "bulk_factor": 1.0, "membership_tier": "Silver"},
        "Bamboo Sheets Set": {"category": "Home", "base_price": 49.99, "bulk_factor": 1.0, "membership_tier": "Silver"},
        "Robot Vacuum": {"category": "Home", "base_price": 199.99, "bulk_factor": 1.0, "membership_tier": "Gold"},
        "Smart Thermostat": {"category": "Home", "base_price": 149.99, "bulk_factor": 1.0, "membership_tier": "Gold"},
        
        # Health & Beauty
        "Vitamins Multivitamin 500ct": {"category": "Health", "base_price": 19.99, "bulk_factor": 1.5, "membership_tier": "Basic"},
        "Protein Powder 5lb": {"category": "Health", "base_price": 39.99, "bulk_factor": 1.3, "membership_tier": "Silver"},
        "Omega-3 Supplements": {"category": "Health", "base_price": 24.99, "bulk_factor": 1.4, "membership_tier": "Silver"},
        "Collagen Peptides": {"category": "Health", "base_price": 29.99, "bulk_factor": 1.2, "membership_tier": "Silver"},
        "Probiotics 60ct": {"category": "Health", "base_price": 34.99, "bulk_factor": 1.3, "membership_tier": "Silver"},
        "Vitamin D3 1000ct": {"category": "Health", "base_price": 14.99, "bulk_factor": 1.6, "membership_tier": "Basic"},
        "Magnesium Glycinate": {"category": "Health", "base_price": 22.99, "bulk_factor": 1.4, "membership_tier": "Silver"},
        "Turmeric Curcumin": {"category": "Health", "base_price": 18.99, "bulk_factor": 1.3, "membership_tier": "Basic"},
        "Ashwagandha": {"category": "Health", "base_price": 26.99, "bulk_factor": 1.2, "membership_tier": "Silver"},
        "Melatonin": {"category": "Health", "base_price": 12.99, "bulk_factor": 1.5, "membership_tier": "Basic"},
        
        # Automotive & Tools
        "Michelin Tires Set of 4": {"category": "Automotive", "base_price": 599.99, "bulk_factor": 1.0, "membership_tier": "Gold"},
        "Car Battery Group 24F": {"category": "Automotive", "base_price": 129.99, "bulk_factor": 1.0, "membership_tier": "Silver"},
        "Motor Oil 5W-30 6qt": {"category": "Automotive", "base_price": 24.99, "bulk_factor": 1.2, "membership_tier": "Basic"},
        "Jump Starter Pack": {"category": "Automotive", "base_price": 79.99, "bulk_factor": 1.0, "membership_tier": "Silver"},
        "Cordless Drill Set": {"category": "Tools", "base_price": 199.99, "bulk_factor": 1.0, "membership_tier": "Silver"},
        "Tool Chest 26\"": {"category": "Tools", "base_price": 299.99, "bulk_factor": 1.0, "membership_tier": "Gold"},
        "Work Gloves 12pk": {"category": "Tools", "base_price": 19.99, "bulk_factor": 1.3, "membership_tier": "Basic"},
        "Safety Glasses 6pk": {"category": "Tools", "base_price": 14.99, "bulk_factor": 1.4, "membership_tier": "Basic"},
        "Extension Cord 50ft": {"category": "Tools", "base_price": 29.99, "bulk_factor": 1.0, "membership_tier": "Silver"},
        "Flashlight LED": {"category": "Tools", "base_price": 24.99, "bulk_factor": 1.0, "membership_tier": "Silver"},
        
        # Office & School
        "HP Laser Printer": {"category": "Office", "base_price": 199.99, "bulk_factor": 1.0, "membership_tier": "Silver"},
        "Office Chair Ergonomic": {"category": "Office", "base_price": 149.99, "bulk_factor": 1.0, "membership_tier": "Silver"},
        "Desk Lamp LED": {"category": "Office", "base_price": 39.99, "bulk_factor": 1.0, "membership_tier": "Silver"},
        "Notebooks 12pk": {"category": "Office", "base_price": 19.99, "bulk_factor": 1.4, "membership_tier": "Basic"},
        "Pens Bulk 50ct": {"category": "Office", "base_price": 14.99, "bulk_factor": 1.5, "membership_tier": "Basic"},
        "File Folders 100ct": {"category": "Office", "base_price": 24.99, "bulk_factor": 1.3, "membership_tier": "Basic"},
        "Stapler Heavy Duty": {"category": "Office", "base_price": 29.99, "bulk_factor": 1.0, "membership_tier": "Silver"},
        "Paper Shredder": {"category": "Office", "base_price": 79.99, "bulk_factor": 1.0, "membership_tier": "Silver"},
        "Calculator Scientific": {"category": "Office", "base_price": 19.99, "bulk_factor": 1.0, "membership_tier": "Silver"},
        "Whiteboard 4x3": {"category": "Office", "base_price": 49.99, "bulk_factor": 1.0, "membership_tier": "Silver"},
        
        # Clothing & Apparel
        "Levi's Jeans 501": {"category": "Clothing", "base_price": 39.99, "bulk_factor": 1.0, "membership_tier": "Silver"},
        "Nike Air Max": {"category": "Clothing", "base_price": 89.99, "bulk_factor": 1.0, "membership_tier": "Silver"},
        "Adidas Hoodie": {"category": "Clothing", "base_price": 29.99, "bulk_factor": 1.0, "membership_tier": "Silver"},
        "Under Armour T-Shirt": {"category": "Clothing", "base_price": 19.99, "bulk_factor": 1.0, "membership_tier": "Silver"},
        "North Face Jacket": {"category": "Clothing", "base_price": 79.99, "bulk_factor": 1.0, "membership_tier": "Silver"},
        "Polo Ralph Lauren": {"category": "Clothing", "base_price": 24.99, "bulk_factor": 1.0, "membership_tier": "Silver"},
        "Calvin Klein Underwear 6pk": {"category": "Clothing", "base_price": 29.99, "bulk_factor": 1.2, "membership_tier": "Basic"},
        "Socks Athletic 12pk": {"category": "Clothing", "base_price": 19.99, "bulk_factor": 1.3, "membership_tier": "Basic"},
        "Work Boots Steel Toe": {"category": "Clothing", "base_price": 79.99, "bulk_factor": 1.0, "membership_tier": "Silver"},
        "Baseball Cap": {"category": "Clothing", "base_price": 14.99, "bulk_factor": 1.0, "membership_tier": "Silver"},
        
        # Sports & Recreation
        "Yoga Mat Premium": {"category": "Sports", "base_price": 29.99, "bulk_factor": 1.0, "membership_tier": "Silver"},
        "Dumbbells 20lb Set": {"category": "Sports", "base_price": 49.99, "bulk_factor": 1.0, "membership_tier": "Silver"},
        "Resistance Bands": {"category": "Sports", "base_price": 19.99, "bulk_factor": 1.0, "membership_tier": "Silver"},
        "Jump Rope": {"category": "Sports", "base_price": 9.99, "bulk_factor": 1.0, "membership_tier": "Basic"},
        "Water Bottle 32oz": {"category": "Sports", "base_price": 14.99, "bulk_factor": 1.0, "membership_tier": "Basic"},
        "Tennis Racket": {"category": "Sports", "base_price": 79.99, "bulk_factor": 1.0, "membership_tier": "Silver"},
        "Golf Balls 24pk": {"category": "Sports", "base_price": 39.99, "bulk_factor": 1.2, "membership_tier": "Silver"},
        "Basketball Official": {"category": "Sports", "base_price": 24.99, "bulk_factor": 1.0, "membership_tier": "Silver"},
        "Soccer Ball": {"category": "Sports", "base_price": 19.99, "bulk_factor": 1.0, "membership_tier": "Silver"},
        "Frisbee Disc": {"category": "Sports", "base_price": 9.99, "bulk_factor": 1.0, "membership_tier": "Basic"}
    }
    
    # Generate base data
    data = []
    
    for date in dates:
        for store in stores:
            for product in pricesmart_products:
                # Store characteristics
                store_idx = stores.index(store)
                location = store_locations[store_idx % len(store_locations)]
                size = store_sizes[store_idx % len(store_sizes)]
                
                # Product characteristics
                product_data = product_info[product]
                category = product_data["category"]
                base_price = product_data["base_price"]
                bulk_factor = product_data["bulk_factor"]
                membership_tier = product_data["membership_tier"]
                
                # Membership tier effects
                membership_multiplier = 1.0
                if membership_tier == "Gold":
                    membership_multiplier = 1.3  # Gold members buy more
                elif membership_tier == "Silver":
                    membership_multiplier = 1.1  # Silver members buy moderately more
                else:  # Basic
                    membership_multiplier = 0.9  # Basic members buy less
                
                # Seasonal effects (warehouse clubs have different patterns)
                month = date.month
                seasonal_multiplier = 1.0
                if month in [11, 12]:  # Holiday season - bulk buying
                    seasonal_multiplier = 1.6
                elif month in [1]:  # Post-holiday returns and new year
                    seasonal_multiplier = 0.8
                elif month in [6, 7, 8]:  # Summer - outdoor items
                    seasonal_multiplier = 1.2
                elif month in [9]:  # Back to school
                    seasonal_multiplier = 1.4
                
                # Day of week effects (weekends are busier at warehouse clubs)
                weekday = date.weekday()
                if weekday < 5:  # Weekday
                    day_multiplier = 0.8
                else:  # Weekend
                    day_multiplier = 1.4
                
                # Store size effects (all warehouse clubs are large)
                size_multiplier = 1.0
                if size == "Extra Large":
                    size_multiplier = 1.2
                
                # Location effects
                location_multiplier = 1.0
                if location in ["San Diego", "Tijuana"]:  # US/Mexico border - higher volume
                    location_multiplier = 1.3
                elif location in ["Guatemala City"]:  # Major city
                    location_multiplier = 1.1
                
                # Random factors
                random_factor = np.random.uniform(0.7, 1.3)
                
                # Calculate units sold (warehouse clubs sell in bulk)
                base_units = np.random.poisson(2)  # Lower base units but higher volume per sale
                units_sold = int(base_units * bulk_factor * membership_multiplier * seasonal_multiplier * day_multiplier * size_multiplier * location_multiplier * random_factor)
                
                # Calculate revenue
                revenue = units_sold * base_price
                
                # Promotions (less frequent but bigger discounts at warehouse clubs)
                is_promotion = np.random.random() < 0.08  # 8% chance of promotion
                promotion_discount = 0.0
                if is_promotion:
                    promotion_discount = np.random.uniform(0.15, 0.35)  # 15-35% discount
                    revenue = revenue * (1 - promotion_discount)
                
                # Add some missing data (realistic)
                if np.random.random() < 0.01:  # 1% missing data
                    units_sold = None
                    revenue = None
                
                data.append({
                    'date': date.strftime('%Y-%m-%d'),
                    'store_id': store,
                    'store_location': location,
                    'store_size': size,
                    'product_name': product,
                    'product_category': category,
                    'brand': 'PriceSmart',
                    'membership_tier': membership_tier,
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
                    'is_back_to_school': month == 9,
                    'is_summer_season': month in [6, 7, 8]
                })
    
    return pd.DataFrame(data)

# Page configuration
st.set_page_config(
    page_title="Retail AI - AI-Driven Retail Insights",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #1f77b4;
    }
    .success-message {
        background-color: #d4edda;
        color: #155724;
        padding: 1rem;
        border-radius: 0.5rem;
        border: 1px solid #c3e6cb;
    }
    .info-box {
        background-color: #d1ecf1;
        color: #0c5460;
        padding: 1rem;
        border-radius: 0.5rem;
        border: 1px solid #bee5eb;
    }
</style>
""", unsafe_allow_html=True)

def main():
    # Header
    st.markdown('<h1 class="main-header">🏪 Retail AI</h1>', unsafe_allow_html=True)
    st.markdown('<p style="text-align: center; font-size: 1.4rem; color: #1f77b4; font-weight: 600; margin-bottom: 0.5rem;">Empowering Retail Excellence through AI-Driven Insights and Optimization</p>', unsafe_allow_html=True)
    st.markdown('<p style="text-align: center; font-size: 1.1rem; color: #666; margin-bottom: 2rem;">Generate realistic retail data including Campbell\'s soup sales with seasonal patterns</p>', unsafe_allow_html=True)
    
    # Sidebar for configuration
    with st.sidebar:
        st.header("⚙️ Configuration")
        
        # Data type selection
        st.subheader("Data Type")
        data_type = st.selectbox(
            "Select Data Type",
            ["General Retail", "Campbell's Soup", "PriceSmart"],
            help="Choose between general retail data, Campbell's soup-specific data, or PriceSmart warehouse club data"
        )
        
        # Data generation parameters
        st.subheader("Data Parameters")
        num_days = st.slider("Number of Days", min_value=30, max_value=730, value=365, step=30)
        num_stores = st.slider("Number of Stores", min_value=2, max_value=10, value=5)
        
        if data_type == "General Retail":
            num_products = st.slider("Number of Products", min_value=10, max_value=50, value=20)
        elif data_type == "Campbell's Soup":
            st.info("🍲 Campbell's data includes 15 soup varieties")
            num_products = 15
        else:  # PriceSmart
            st.info("🏪 PriceSmart data includes 70 warehouse club products")
            num_products = 70
        
        # Generate data button
        if st.button("🔄 Generate New Data", type="primary"):
            st.session_state.generate_new_data = True
            st.session_state.data_type = data_type
        
        st.divider()
        
        # Quick actions
        st.subheader("Quick Actions")
        if st.button("📊 View Sample Data"):
            st.session_state.show_sample = True
        if st.button("📈 Show Analytics"):
            st.session_state.show_analytics = True
        if st.button("🎯 Prediction Demo"):
            st.session_state.show_predictions = True

    # Main content area
    tab1, tab2, tab3, tab4, tab5 = st.tabs(["📊 Data Overview", "📈 Analytics", "🎯 Predictions", "📁 Export Data", "ℹ️ About"])
    
    with tab1:
        show_data_overview(num_days, num_stores, num_products)
    
    with tab2:
        show_analytics()
    
    with tab3:
        show_predictions_demo()
    
    with tab4:
        show_export_options()
    
    with tab5:
        show_about_info()

def show_data_overview(num_days, num_stores, num_products):
    """Display data overview and basic statistics."""
    
    # Generate or load data
    if 'generate_new_data' in st.session_state and st.session_state.generate_new_data:
        data_type = st.session_state.get('data_type', 'General Retail')
        
        if data_type == "Campbell's Soup":
            with st.spinner("Generating Campbell's soup sales data..."):
                df = generate_campbells_data(num_days, num_stores)
                st.session_state.data = df
                st.session_state.generate_new_data = False
                st.success("✅ Campbell's soup data generated successfully!")
        elif data_type == "PriceSmart":
            with st.spinner("Generating PriceSmart warehouse club data..."):
                df = generate_pricesmart_data(num_days, num_stores)
                st.session_state.data = df
                st.session_state.generate_new_data = False
                st.success("✅ PriceSmart warehouse club data generated successfully!")
        else:
            with st.spinner("Generating retail sales data..."):
                df = generate_retail_sales_data(num_days, num_stores, num_products)
                st.session_state.data = df
                st.session_state.generate_new_data = False
                st.success("✅ Data generated successfully!")
    
    if 'data' not in st.session_state:
        st.info("👆 Click 'Generate New Data' in the sidebar to create sample data")
        return
    
    df = st.session_state.data
    
    # Key metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total Records", f"{len(df):,}")
    
    with col2:
        st.metric("Date Range", f"{df['date'].min()} to {df['date'].max()}")
    
    with col3:
        st.metric("Total Revenue", f"${df['revenue'].sum():,.2f}")
    
    with col4:
        st.metric("Total Units Sold", f"{df['units_sold'].sum():,}")
    
    # Data preview
    st.subheader("📋 Data Preview")
    
    # Filter options
    col1, col2, col3 = st.columns(3)
    
    with col1:
        stores = ['All'] + sorted(df['store_id'].unique().tolist())
        selected_store = st.selectbox("Filter by Store", stores)
    
    with col2:
        if 'product_name' in df.columns:  # Campbell's or PriceSmart data
            products = ['All'] + sorted(df['product_name'].unique().tolist())
            selected_product = st.selectbox("Filter by Product", products)
            categories = ['All'] + sorted(df['product_category'].unique().tolist())
            selected_category = st.selectbox("Filter by Category", categories)
        else:  # General retail data
            categories = ['All'] + sorted(df['product_category'].unique().tolist())
            selected_category = st.selectbox("Filter by Category", categories)
            selected_product = None
    
    with col3:
        date_range = st.date_input("Date Range", value=[pd.to_datetime(df['date'].min()), pd.to_datetime(df['date'].max())])
    
    # Apply filters
    filtered_df = df.copy()
    
    if selected_store != 'All':
        filtered_df = filtered_df[filtered_df['store_id'] == selected_store]
    
    if selected_category != 'All':
        filtered_df = filtered_df[filtered_df['product_category'] == selected_category]
    
    if selected_product is not None and selected_product != 'All':
        filtered_df = filtered_df[filtered_df['product_name'] == selected_product]
    
    if len(date_range) == 2:
        start_date, end_date = date_range
        filtered_df = filtered_df[
            (pd.to_datetime(filtered_df['date']) >= pd.to_datetime(start_date)) &
            (pd.to_datetime(filtered_df['date']) <= pd.to_datetime(end_date))
        ]
    
    # Display filtered data
    st.dataframe(
        filtered_df.head(100),
        use_container_width=True,
        height=400
    )
    
    # Show data info
    st.info(f"Showing {len(filtered_df):,} records (filtered from {len(df):,} total records)")

def show_analytics():
    """Display interactive analytics and visualizations."""
    
    if 'data' not in st.session_state:
        st.info("👆 Generate data first using the sidebar")
        return
    
    df = st.session_state.data
    
    st.subheader("📈 Sales Analytics")
    
    # Daily sales trend
    daily_sales = df.groupby('date').agg({
        'revenue': 'sum',
        'units_sold': 'sum'
    }).reset_index()
    
    # Create subplots
    fig = make_subplots(
        rows=2, cols=2,
        subplot_titles=('Daily Revenue Trend', 'Daily Units Sold', 'Revenue by Store', 'Revenue by Category'),
        specs=[[{"secondary_y": False}, {"secondary_y": False}],
               [{"secondary_y": False}, {"secondary_y": False}]]
    )
    
    # Daily revenue trend
    fig.add_trace(
        go.Scatter(x=daily_sales['date'], y=daily_sales['revenue'], 
                  mode='lines', name='Daily Revenue', line=dict(color='#1f77b4')),
        row=1, col=1
    )
    
    # Daily units sold
    fig.add_trace(
        go.Scatter(x=daily_sales['date'], y=daily_sales['units_sold'], 
                  mode='lines', name='Daily Units', line=dict(color='#ff7f0e')),
        row=1, col=2
    )
    
    # Revenue by store
    store_revenue = df.groupby('store_id')['revenue'].sum().reset_index()
    fig.add_trace(
        go.Bar(x=store_revenue['store_id'], y=store_revenue['revenue'], 
               name='Store Revenue', marker_color='#2ca02c'),
        row=2, col=1
    )
    
    # Revenue by category
    category_revenue = df.groupby('product_category')['revenue'].sum().reset_index()
    fig.add_trace(
        go.Bar(x=category_revenue['product_category'], y=category_revenue['revenue'], 
               name='Category Revenue', marker_color='#d62728'),
        row=2, col=2
    )
    
    fig.update_layout(height=800, showlegend=False)
    st.plotly_chart(fig, use_container_width=True)
    
    # Additional analytics
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("🏪 Store Performance")
        if 'product_name' in df.columns:  # Campbell's data
            store_perf = df.groupby(['store_id', 'store_location', 'store_size']).agg({
                'revenue': 'sum',
                'units_sold': 'sum'
            }).reset_index()
        else:  # General retail data
            store_perf = df.groupby(['store_id', 'store_location', 'store_size']).agg({
                'revenue': 'sum',
                'units_sold': 'sum'
            }).reset_index()
        
        # Sort by revenue
        store_perf = store_perf.sort_values('revenue', ascending=False)
        st.dataframe(store_perf, use_container_width=True)
    
    with col2:
        st.subheader("📦 Product Performance")
        if 'product_name' in df.columns:  # Campbell's data
            product_perf = df.groupby(['product_name', 'product_category', 'brand']).agg({
                'revenue': 'sum',
                'units_sold': 'sum',
                'unit_price': 'mean'
            }).reset_index()
        else:  # General retail data
            product_perf = df.groupby(['product_id', 'product_category', 'brand']).agg({
                'revenue': 'sum',
                'units_sold': 'sum',
                'unit_price': 'mean'
            }).reset_index()
        
        # Sort by revenue
        product_perf = product_perf.sort_values('revenue', ascending=False)
        st.dataframe(product_perf.head(10), use_container_width=True)
    
    # Seasonal analysis
    st.subheader("📅 Seasonal Analysis")
    
    # Monthly revenue
    monthly_revenue = df.groupby('month')['revenue'].sum().reset_index()
    monthly_revenue['month_name'] = pd.to_datetime(monthly_revenue['month'], format='%m').dt.month_name()
    
    fig_monthly = px.bar(monthly_revenue, x='month_name', y='revenue', 
                        title='Monthly Revenue Distribution',
                        color='revenue', color_continuous_scale='Blues')
    st.plotly_chart(fig_monthly, use_container_width=True)
    
    # Weekend vs Weekday analysis
    weekend_analysis = df.groupby('is_weekend').agg({
        'revenue': 'mean',
        'units_sold': 'mean'
    }).reset_index()
    weekend_analysis['day_type'] = weekend_analysis['is_weekend'].map({True: 'Weekend', False: 'Weekday'})
    
    col1, col2 = st.columns(2)
    
    with col1:
        fig_weekend = px.bar(weekend_analysis, x='day_type', y='revenue', 
                            title='Average Revenue: Weekend vs Weekday')
        st.plotly_chart(fig_weekend, use_container_width=True)
    
    with col2:
        fig_units = px.bar(weekend_analysis, x='day_type', y='units_sold', 
                          title='Average Units Sold: Weekend vs Weekday')
        st.plotly_chart(fig_units, use_container_width=True)
    
    # Campbell's Soup specific insights
    if 'product_name' in df.columns and 'is_winter_season' in df.columns:
        st.subheader("🍲 Campbell's Soup Insights")
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Winter vs Summer sales
            winter_analysis = df.groupby('is_winter_season').agg({
                'revenue': 'mean',
                'units_sold': 'mean'
            }).reset_index()
            winter_analysis['season'] = winter_analysis['is_winter_season'].map({True: 'Winter', False: 'Summer'})
            
            fig_winter = px.bar(winter_analysis, x='season', y='revenue', 
                               title='Average Revenue: Winter vs Summer',
                               color='revenue', color_continuous_scale='Reds')
            st.plotly_chart(fig_winter, use_container_width=True)
        
        with col2:
            # Top performing soups
            top_soups = df.groupby('product_name')['revenue'].sum().reset_index().sort_values('revenue', ascending=False).head(5)
            fig_soups = px.bar(top_soups, x='revenue', y='product_name', 
                              title='Top 5 Performing Soups',
                              orientation='h', color='revenue', color_continuous_scale='Blues')
            st.plotly_chart(fig_soups, use_container_width=True)
        
        # Soup category performance
        st.subheader("🥣 Soup Category Performance")
        category_perf = df.groupby('product_category').agg({
            'revenue': 'sum',
            'units_sold': 'sum',
            'unit_price': 'mean'
        }).reset_index().sort_values('revenue', ascending=False)
        
        col1, col2 = st.columns(2)
        
        with col1:
            fig_category = px.pie(category_perf, values='revenue', names='product_category',
                                 title='Revenue Distribution by Soup Category')
            st.plotly_chart(fig_category, use_container_width=True)
        
        with col2:
            st.dataframe(category_perf, use_container_width=True)
    
    # PriceSmart specific insights
    if 'product_name' in df.columns and 'membership_tier' in df.columns and 'brand' in df.columns and df['brand'].iloc[0] == 'PriceSmart':
        st.subheader("🏪 PriceSmart Warehouse Club Insights")
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Membership tier analysis
            membership_analysis = df.groupby('membership_tier').agg({
                'revenue': 'sum',
                'units_sold': 'sum'
            }).reset_index()
            
            fig_membership = px.bar(membership_analysis, x='membership_tier', y='revenue',
                                   title='Revenue by Membership Tier',
                                   color='revenue', color_continuous_scale='Greens')
            st.plotly_chart(fig_membership, use_container_width=True)
        
        with col2:
            # Top performing products
            top_products = df.groupby('product_name')['revenue'].sum().reset_index().sort_values('revenue', ascending=False).head(5)
            fig_products = px.bar(top_products, x='revenue', y='product_name',
                                 title='Top 5 Performing Products',
                                 orientation='h', color='revenue', color_continuous_scale='Blues')
            st.plotly_chart(fig_products, use_container_width=True)
        
        # Seasonal analysis for warehouse clubs
        st.subheader("📅 Warehouse Club Seasonal Patterns")
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Holiday season vs regular
            holiday_analysis = df.groupby('is_holiday_season').agg({
                'revenue': 'mean',
                'units_sold': 'mean'
            }).reset_index()
            holiday_analysis['season_type'] = holiday_analysis['is_holiday_season'].map({True: 'Holiday Season', False: 'Regular Season'})
            
            fig_holiday = px.bar(holiday_analysis, x='season_type', y='revenue',
                                title='Average Revenue: Holiday vs Regular Season',
                                color='revenue', color_continuous_scale='Reds')
            st.plotly_chart(fig_holiday, use_container_width=True)
        
        with col2:
            # Back to school analysis
            if 'is_back_to_school' in df.columns:
                school_analysis = df.groupby('is_back_to_school').agg({
                    'revenue': 'mean',
                    'units_sold': 'mean'
                }).reset_index()
                school_analysis['period'] = school_analysis['is_back_to_school'].map({True: 'Back to School', False: 'Other Months'})
                
                fig_school = px.bar(school_analysis, x='period', y='revenue',
                                   title='Average Revenue: Back to School vs Other Months',
                                   color='revenue', color_continuous_scale='Purples')
                st.plotly_chart(fig_school, use_container_width=True)
        
        # Category performance for warehouse clubs
        st.subheader("📦 Warehouse Club Category Performance")
        category_perf = df.groupby('product_category').agg({
            'revenue': 'sum',
            'units_sold': 'sum',
            'unit_price': 'mean'
        }).reset_index().sort_values('revenue', ascending=False)
        
        col1, col2 = st.columns(2)
        
        with col1:
            fig_category = px.pie(category_perf, values='revenue', names='product_category',
                                 title='Revenue Distribution by Category')
            st.plotly_chart(fig_category, use_container_width=True)
        
        with col2:
            st.dataframe(category_perf, use_container_width=True)

def show_predictions_demo():
    """Demonstrate prediction capabilities."""
    
    if 'data' not in st.session_state:
        st.info("👆 Generate data first using the sidebar")
        return
    
    df = st.session_state.data
    
    st.subheader("🎯 Prediction Demo")
    st.markdown("This section demonstrates how the generated data can be used for various prediction tasks.")
    
    # Generate prediction datasets
    with st.spinner("Creating prediction datasets..."):
        if 'product_name' in df.columns:  # Campbell's or PriceSmart data
            # Create specific datasets based on data type
            df_clean = df.dropna()
            datasets = {}
            
            # 1. Daily Sales Prediction
            agg_columns = {
                'units_sold': 'sum',
                'revenue': 'sum',
                'is_promotion': 'any',
                'is_weekend': 'first',
                'is_holiday_season': 'first'
            }
            
            # Add data-specific columns
            if 'is_winter_season' in df.columns:  # Campbell's data
                agg_columns['is_winter_season'] = 'first'
            elif 'is_back_to_school' in df.columns:  # PriceSmart data
                agg_columns['is_back_to_school'] = 'first'
                agg_columns['is_summer_season'] = 'first'
            
            daily_sales = df_clean.groupby(['date', 'store_id']).agg(agg_columns).reset_index()
            
            daily_sales['day_of_week'] = pd.to_datetime(daily_sales['date']).dt.day_name()
            daily_sales['month'] = pd.to_datetime(daily_sales['date']).dt.month
            daily_sales['quarter'] = pd.to_datetime(daily_sales['date']).dt.quarter
            
            datasets['daily_sales'] = daily_sales
            
            # 2. Product Performance Prediction (using product_name)
            product_performance = df_clean.groupby(['product_name', 'product_category', 'brand']).agg({
                'units_sold': ['sum', 'mean', 'std'],
                'revenue': ['sum', 'mean', 'std'],
                'unit_price': 'mean'
            }).reset_index()
            
            # Flatten column names
            product_performance.columns = ['product_name', 'product_category', 'brand', 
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
        else:  # General retail data
            datasets = create_prediction_datasets(df)
    
    # Prediction task selection
    if 'product_name' in df.columns and 'brand' in df.columns and df['brand'].iloc[0] == 'PriceSmart':  # PriceSmart data
        prediction_task = st.selectbox(
            "Select Prediction Task",
            ["Daily Sales Prediction", "Product Performance Prediction", "Store Performance Prediction", "Category Analysis", "Membership Tier Analysis", "Seasonal Analysis"]
        )
    elif 'product_name' in df.columns:  # Campbell's data
        prediction_task = st.selectbox(
            "Select Prediction Task",
            ["Daily Sales Prediction", "Soup Performance Prediction", "Store Performance Prediction", "Soup Category Analysis", "Winter vs Summer Prediction"]
        )
    else:  # General retail data
        prediction_task = st.selectbox(
            "Select Prediction Task",
            ["Daily Sales Prediction", "Product Performance Prediction", "Store Performance Prediction", "Category Analysis"]
        )
    
    if prediction_task == "Daily Sales Prediction":
        st.subheader("📅 Daily Sales Prediction")
        
        # Show sample data
        st.write("**Sample Daily Sales Data:**")
        st.dataframe(datasets['daily_sales'].head(10), use_container_width=True)
        
        # Show store locations
        st.write("**PriceSmart Store Locations:**")
        store_locations = df[['store_id', 'store_location', 'store_size']].drop_duplicates().sort_values('store_id')
        st.dataframe(store_locations, use_container_width=True)
        
        # Prediction simulation
        st.write("**Prediction Simulation:**")
        col1, col2 = st.columns(2)
        
        with col1:
            # Create store options with location info
            store_options = df[['store_id', 'store_location']].drop_duplicates()
            store_options['display_name'] = store_options['store_id'] + ' - ' + store_options['store_location']
            store_choice = st.selectbox("Select Store", store_options['display_name'].unique())
            selected_store = store_choice.split(' - ')[0]  # Extract store_id
            selected_location = store_choice.split(' - ')[1]  # Extract location
            
            prediction_days = st.slider("Days to Predict", 1, 30, 7)
            
            # Display selected store info
            st.info(f"📍 **Selected Store:** {selected_store}  \n🏪 **Location:** {selected_location}")
        
        with col2:
            st.write("**Prediction Features:**")
            st.write("• Store ID & Location")
            st.write("• Store Size")
            st.write("• Day of Week")
            st.write("• Month/Quarter")
            st.write("• Weekend Flag")
            st.write("• Holiday Season Flag")
            st.write("• Promotion Status")
        
        # Simulate prediction
        if st.button("🔮 Generate Prediction"):
            # Get recent data for the selected store
            store_data = datasets['daily_sales'][datasets['daily_sales']['store_id'] == selected_store]
            recent_avg = store_data['revenue'].tail(30).mean()
            
            # Simple prediction (in reality, this would use a trained model)
            predictions = []
            for i in range(prediction_days):
                # Add some randomness to make it realistic
                pred_revenue = recent_avg * np.random.uniform(0.8, 1.2)
                predictions.append({
                    'date': (datetime.now() + timedelta(days=i+1)).strftime('%Y-%m-%d'),
                    'store_id': selected_store,
                    'store_location': selected_location,
                    'predicted_revenue': round(pred_revenue, 2),
                    'confidence': round(np.random.uniform(0.7, 0.95), 2)
                })
            
            pred_df = pd.DataFrame(predictions)
            st.success(f"✅ Generated predictions for {prediction_days} days for {selected_store} ({selected_location})")
            st.dataframe(pred_df, use_container_width=True)
            
            # Visualize predictions
            fig = px.line(pred_df, x='date', y='predicted_revenue', 
                         title=f'Predicted Revenue for {selected_store} - {selected_location}',
                         markers=True)
            st.plotly_chart(fig, use_container_width=True)
    
    elif prediction_task == "Product Performance Prediction":
        st.subheader("📦 Product Performance Prediction")
        
        st.write("**Product Performance Data:**")
        st.dataframe(datasets['product_performance'].head(10), use_container_width=True)
        
        # Product analysis
        col1, col2 = st.columns(2)
        
        with col1:
            st.write("**Top Performing Products:**")
            top_products = datasets['product_performance'].nlargest(5, 'total_revenue')
            st.dataframe(top_products[['product_id', 'product_category', 'total_revenue', 'total_units']])
        
        with col2:
            st.write("**Category Performance:**")
            category_perf = datasets['category_performance'].sort_values('total_revenue', ascending=False)
            st.dataframe(category_perf[['product_category', 'total_revenue', 'total_units']])
    
    elif prediction_task == "Store Performance Prediction":
        st.subheader("🏪 Store Performance Prediction")
        
        st.write("**Store Performance Data:**")
        st.dataframe(datasets['store_performance'], use_container_width=True)
        
        # Store comparison
        fig = px.bar(datasets['store_performance'], x='store_id', y='total_revenue',
                    title='Store Revenue Comparison',
                    color='total_revenue', color_continuous_scale='Viridis')
        st.plotly_chart(fig, use_container_width=True)
    
    elif prediction_task == "Category Analysis":
        st.subheader("📊 Category Analysis")
        
        st.write("**Category Performance Data:**")
        st.dataframe(datasets['category_performance'], use_container_width=True)
        
        # Category visualization
        fig = px.pie(datasets['category_performance'], values='total_revenue', names='product_category',
                    title='Revenue Distribution by Category')
        st.plotly_chart(fig, use_container_width=True)
    
    elif prediction_task == "Soup Performance Prediction":
        st.subheader("🍲 Soup Performance Prediction")
        
        # Create soup performance data
        soup_perf = df.groupby(['product_name', 'product_category', 'brand']).agg({
            'revenue': ['sum', 'mean', 'std'],
            'units_sold': ['sum', 'mean', 'std'],
            'unit_price': 'mean'
        }).reset_index()
        
        # Flatten column names
        soup_perf.columns = ['product_name', 'product_category', 'brand', 
                            'total_revenue', 'avg_revenue', 'std_revenue',
                            'total_units', 'avg_units', 'std_units', 'avg_price']
        
        st.write("**Soup Performance Data:**")
        st.dataframe(soup_perf, use_container_width=True)
        
        # Top performing soups
        top_soups = soup_perf.nlargest(5, 'total_revenue')
        fig = px.bar(top_soups, x='total_revenue', y='product_name', 
                    title='Top 5 Performing Soups',
                    orientation='h', color='total_revenue', color_continuous_scale='Blues')
        st.plotly_chart(fig, use_container_width=True)
    
    elif prediction_task == "Soup Category Analysis":
        st.subheader("🥣 Soup Category Analysis")
        
        # Create soup category performance
        soup_category_perf = df.groupby('product_category').agg({
            'revenue': ['sum', 'mean', 'std'],
            'units_sold': ['sum', 'mean', 'std'],
            'unit_price': 'mean'
        }).reset_index()
        
        # Flatten column names
        soup_category_perf.columns = ['product_category', 'total_revenue', 'avg_revenue', 'std_revenue',
                                    'total_units', 'avg_units', 'std_units', 'avg_price']
        
        st.write("**Soup Category Performance Data:**")
        st.dataframe(soup_category_perf, use_container_width=True)
        
        # Category visualization
        fig = px.pie(soup_category_perf, values='total_revenue', names='product_category',
                    title='Revenue Distribution by Soup Category')
        st.plotly_chart(fig, use_container_width=True)
    
    elif prediction_task == "Winter vs Summer Prediction":
        st.subheader("❄️ Winter vs Summer Prediction")
        
        # Create seasonal analysis
        seasonal_analysis = df.groupby(['is_winter_season', 'product_name']).agg({
            'revenue': 'sum',
            'units_sold': 'sum'
        }).reset_index()
        
        seasonal_analysis['season'] = seasonal_analysis['is_winter_season'].map({True: 'Winter', False: 'Summer'})
        
        st.write("**Seasonal Performance Data:**")
        st.dataframe(seasonal_analysis, use_container_width=True)
        
        # Winter vs Summer comparison
        season_comparison = seasonal_analysis.groupby('season').agg({
            'revenue': 'sum',
            'units_sold': 'sum'
        }).reset_index()
        
        col1, col2 = st.columns(2)
        
        with col1:
            fig_revenue = px.bar(season_comparison, x='season', y='revenue',
                               title='Total Revenue: Winter vs Summer',
                               color='revenue', color_continuous_scale='Reds')
            st.plotly_chart(fig_revenue, use_container_width=True)
        
        with col2:
            fig_units = px.bar(season_comparison, x='season', y='units_sold',
                             title='Total Units Sold: Winter vs Summer',
                             color='units_sold', color_continuous_scale='Blues')
            st.plotly_chart(fig_units, use_container_width=True)
    
    elif prediction_task == "Membership Tier Analysis":
        st.subheader("👥 Membership Tier Analysis")
        
        # Create membership tier analysis
        membership_analysis = df.groupby(['membership_tier', 'product_category']).agg({
            'revenue': 'sum',
            'units_sold': 'sum'
        }).reset_index()
        
        st.write("**Membership Tier Performance Data:**")
        st.dataframe(membership_analysis, use_container_width=True)
        
        # Membership tier comparison
        tier_comparison = membership_analysis.groupby('membership_tier').agg({
            'revenue': 'sum',
            'units_sold': 'sum'
        }).reset_index()
        
        col1, col2 = st.columns(2)
        
        with col1:
            fig_revenue = px.bar(tier_comparison, x='membership_tier', y='revenue',
                               title='Total Revenue by Membership Tier',
                               color='revenue', color_continuous_scale='Greens')
            st.plotly_chart(fig_revenue, use_container_width=True)
        
        with col2:
            fig_units = px.bar(tier_comparison, x='membership_tier', y='units_sold',
                             title='Total Units Sold by Membership Tier',
                             color='units_sold', color_continuous_scale='Blues')
            st.plotly_chart(fig_units, use_container_width=True)
    
    elif prediction_task == "Seasonal Analysis":
        st.subheader("📅 Seasonal Analysis")
        
        # Create seasonal analysis
        seasonal_analysis = df.groupby(['is_holiday_season', 'is_back_to_school', 'is_summer_season']).agg({
            'revenue': 'sum',
            'units_sold': 'sum'
        }).reset_index()
        
        st.write("**Seasonal Performance Data:**")
        st.dataframe(seasonal_analysis, use_container_width=True)
        
        # Holiday season analysis
        holiday_analysis = df.groupby('is_holiday_season').agg({
            'revenue': 'mean',
            'units_sold': 'mean'
        }).reset_index()
        holiday_analysis['season'] = holiday_analysis['is_holiday_season'].map({True: 'Holiday Season', False: 'Regular Season'})
        
        col1, col2 = st.columns(2)
        
        with col1:
            fig_holiday = px.bar(holiday_analysis, x='season', y='revenue',
                               title='Average Revenue: Holiday vs Regular Season',
                               color='revenue', color_continuous_scale='Reds')
            st.plotly_chart(fig_holiday, use_container_width=True)
        
        with col2:
            fig_units = px.bar(holiday_analysis, x='season', y='units_sold',
                             title='Average Units Sold: Holiday vs Regular Season',
                             color='units_sold', color_continuous_scale='Oranges')
            st.plotly_chart(fig_units, use_container_width=True)

def show_export_options():
    """Show data export options."""
    
    if 'data' not in st.session_state:
        st.info("👆 Generate data first using the sidebar")
        return
    
    df = st.session_state.data
    
    st.subheader("📁 Export Data")
    
    # Export options
    col1, col2 = st.columns(2)
    
    with col1:
        st.write("**Export Historical Data:**")
        csv_data = df.to_csv(index=False)
        st.download_button(
            label="📥 Download CSV",
            data=csv_data,
            file_name=f"retail_sales_data_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
            mime="text/csv"
        )
        
        # JSON export
        json_data = df.to_json(orient='records', indent=2)
        st.download_button(
            label="📥 Download JSON",
            data=json_data,
            file_name=f"retail_sales_data_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json",
            mime="application/json"
        )
    
    with col2:
        st.write("**Export Prediction Datasets:**")
        
        # Generate prediction datasets
        if 'product_name' in df.columns:  # Campbell's or PriceSmart data
            # Create specific datasets based on data type
            df_clean = df.dropna()
            datasets = {}
            
            # 1. Daily Sales Prediction
            agg_columns = {
                'units_sold': 'sum',
                'revenue': 'sum',
                'is_promotion': 'any',
                'is_weekend': 'first',
                'is_holiday_season': 'first'
            }
            
            # Add data-specific columns
            if 'is_winter_season' in df.columns:  # Campbell's data
                agg_columns['is_winter_season'] = 'first'
            elif 'is_back_to_school' in df.columns:  # PriceSmart data
                agg_columns['is_back_to_school'] = 'first'
                agg_columns['is_summer_season'] = 'first'
            
            daily_sales = df_clean.groupby(['date', 'store_id']).agg(agg_columns).reset_index()
            
            daily_sales['day_of_week'] = pd.to_datetime(daily_sales['date']).dt.day_name()
            daily_sales['month'] = pd.to_datetime(daily_sales['date']).dt.month
            daily_sales['quarter'] = pd.to_datetime(daily_sales['date']).dt.quarter
            
            datasets['daily_sales'] = daily_sales
            
            # 2. Product Performance Prediction (using product_name)
            product_performance = df_clean.groupby(['product_name', 'product_category', 'brand']).agg({
                'units_sold': ['sum', 'mean', 'std'],
                'revenue': ['sum', 'mean', 'std'],
                'unit_price': 'mean'
            }).reset_index()
            
            # Flatten column names
            product_performance.columns = ['product_name', 'product_category', 'brand', 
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
        else:  # General retail data
            datasets = create_prediction_datasets(df)
        
        # Create a zip file with all datasets
        import zipfile
        import io
        
        zip_buffer = io.BytesIO()
        with zipfile.ZipFile(zip_buffer, 'w', zipfile.ZIP_DEFLATED) as zip_file:
            # Add main dataset
            zip_file.writestr("historical_data.csv", df.to_csv(index=False))
            
            # Add prediction datasets
            for name, dataset in datasets.items():
                zip_file.writestr(f"{name}.csv", dataset.to_csv(index=False))
        
        zip_buffer.seek(0)
        
        st.download_button(
            label="📦 Download All Datasets (ZIP)",
            data=zip_buffer.getvalue(),
            file_name=f"retail_sales_datasets_{datetime.now().strftime('%Y%m%d_%H%M%S')}.zip",
            mime="application/zip"
        )
    
    # Data summary
    st.subheader("📊 Data Summary")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total Records", f"{len(df):,}")
    
    with col2:
        st.metric("Date Range", f"{df['date'].min()} to {df['date'].max()}")
    
    with col3:
        st.metric("Stores", df['store_id'].nunique())
    
    with col4:
        if 'product_name' in df.columns:  # Campbell's data
            st.metric("Products", df['product_name'].nunique())
        else:  # General retail data
            st.metric("Products", df['product_id'].nunique())
    
    # Data quality info
    st.subheader("🔍 Data Quality")
    
    missing_data = df.isnull().sum()
    missing_percentage = (missing_data / len(df)) * 100
    
    quality_df = pd.DataFrame({
        'Column': missing_data.index,
        'Missing Values': missing_data.values,
        'Missing %': missing_percentage.values
    })
    
    st.dataframe(quality_df, use_container_width=True)

def show_about_info():
    """Show information about the tool."""
    
    st.subheader("ℹ️ About Retail AI")
    
    st.markdown("""
    ### 🤖 Retail AI - AI-Driven Retail Insights
    
    This interactive platform showcases advanced AI-driven retail analytics and data generation capabilities that create realistic historical sales data for testing, optimization, and strategic decision-making.
    
    #### ✨ AI-Powered Features:
    - **Intelligent Data Generation**: AI-driven creation of realistic sales data with seasonal patterns, store variations, and product performance
    - **Multi-Store Analytics**: AI analysis across different store sizes and locations with performance optimization
    - **Smart Product Categorization**: AI-powered product classification with dynamic pricing algorithms
    - **Predictive Seasonal Modeling**: AI-driven seasonal effects, holiday patterns, and trend analysis
    - **Promotional Intelligence**: AI-optimized promotional data with discount tracking and effectiveness metrics
    - **Data Quality Assurance**: AI-powered missing data simulation and quality validation
    
    #### 🎯 AI Applications:
    - **Machine Learning Training**: Generate comprehensive datasets for AI/ML model training and validation
    - **Predictive Analytics**: Test and optimize AI forecasting algorithms and demand prediction models
    - **Business Intelligence**: Create AI-powered dashboards and intelligent reporting systems
    - **System Testing**: Validate AI data processing pipelines and machine learning workflows
    - **AI Demo Platform**: Showcase advanced analytics capabilities and AI-driven insights
    
    #### 📊 Generated Datasets:
    1. **Historical Sales Data**: Complete transaction-level data
    2. **Daily Sales Aggregation**: Store-level daily summaries
    3. **Product Performance**: Product-level metrics and trends
    4. **Store Performance**: Store-level analytics
    5. **Category Analysis**: Category-wise performance metrics
    
    #### 🔧 Technical Details:
    - **Data Volume**: Configurable (30-730 days, 2-10 stores, 10-50 products)
    - **Data Quality**: Includes missing values and data inconsistencies
    - **Export Formats**: CSV, JSON, and ZIP archives
    - **Visualization**: Interactive charts and analytics
    - **Prediction Ready**: Formatted for ML model training
    
    #### 🚀 Getting Started:
    1. Configure data parameters in the sidebar
    2. Click "Generate New Data" to create sample data
    3. Explore the data using the different tabs
    4. Export data in your preferred format
    5. Use the data for your ML or analytics projects
    
    #### 💡 Tips:
    - Use the filters to explore specific stores or categories
    - Check the Analytics tab for insights and patterns
    - Try the Prediction Demo to see ML-ready data formats
    - Export data to use in your own projects
    """)
    
    st.subheader("🛠️ Technical Implementation")
    
    st.code("""
# Key functions in retail_sales_data.py:

def generate_retail_sales_data(num_days, num_stores, num_products):
    # Generates realistic retail sales data with:
    # - Seasonal patterns
    # - Store variations
    # - Product performance
    # - Promotional effects
    # - Missing data simulation

def create_prediction_datasets(df):
    # Creates ML-ready datasets:
    # - Daily sales aggregation
    # - Product performance metrics
    # - Store performance analytics
    # - Category analysis

def create_sample_predictions():
    # Generates sample prediction requests
    # - Daily sales forecasting
    # - Product performance prediction
    # - Store performance analysis
    """, language="python")
    
    st.subheader("📞 Support")
    
    st.markdown("""
    For questions or issues with this demo:
    - Check the data generation parameters
    - Ensure all required dependencies are installed
    - Review the generated data quality metrics
    - Export data and verify in your preferred tool
    """)

if __name__ == "__main__":
    main()
