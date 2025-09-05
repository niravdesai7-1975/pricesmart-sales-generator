#!/usr/bin/env python3
"""
Fast Campbell's Sales Analysis Agent.
Optimized for better performance with large datasets.
"""

import os
import pandas as pd
import numpy as np
from dotenv import load_dotenv
import json
from datetime import datetime, timedelta

class FastCampbellsAnalysis:
    """Fast Campbell's data analysis without loading full dataset each time."""
    
    def __init__(self, data_file="campbells_sales_historical.csv"):
        self.data_file = data_file
        self.df = None
        self.daily_summary = None
        self.product_summary = None
        self.category_summary = None
        self._load_summaries()
    
    def _load_summaries(self):
        """Load pre-computed summaries instead of full dataset."""
        print("🚀 Loading Campbell's data summaries...")
        
        try:
            # Load only essential columns for faster processing
            essential_cols = [
                'date', 'store_id', 'product_name', 'product_category', 'brand',
                'units_sold', 'revenue', 'unit_price', 'is_promotion', 'month'
            ]
            
            # Read in chunks to avoid memory issues
            chunk_size = 10000
            chunks = []
            
            for chunk in pd.read_csv(self.data_file, chunksize=chunk_size, usecols=essential_cols):
                chunks.append(chunk)
            
            self.df = pd.concat(chunks, ignore_index=True)
            
            # Pre-compute summaries for faster queries
            print("📊 Computing daily summaries...")
            self.daily_summary = self.df.groupby('date').agg({
                'units_sold': 'sum',
                'revenue': 'sum',
                'is_promotion': 'any'
            }).reset_index()
            
            print("📦 Computing product summaries...")
            self.product_summary = self.df.groupby(['product_name', 'product_category', 'brand']).agg({
                'units_sold': ['sum', 'mean'],
                'revenue': ['sum', 'mean'],
                'unit_price': 'mean',
                'is_promotion': 'mean'
            }).round(2)
            
            # Flatten column names
            self.product_summary.columns = ['total_units', 'avg_units', 'total_revenue', 'avg_revenue', 'avg_price', 'promotion_rate']
            self.product_summary = self.product_summary.reset_index()
            
            print("📂 Computing category summaries...")
            self.category_summary = self.df.groupby('product_category').agg({
                'units_sold': ['sum', 'mean'],
                'revenue': ['sum', 'mean'],
                'unit_price': 'mean'
            }).round(2)
            
            self.category_summary.columns = ['total_units', 'avg_units', 'total_revenue', 'avg_revenue', 'avg_price']
            self.category_summary = self.category_summary.reset_index()
            
            print(f"✅ Loaded {len(self.df):,} records with pre-computed summaries")
            
        except Exception as e:
            print(f"❌ Error loading data: {e}")
            self._create_sample_data()
    
    def _create_sample_data(self):
        """Create sample data if file not found."""
        print("📝 Creating sample data...")
        self.df = pd.DataFrame({
            'date': ['2024-09-01', '2024-09-02', '2024-09-03'],
            'product_name': ['Campbell\'s Chicken Noodle Soup', 'Campbell\'s Tomato Soup'],
            'units_sold': [10, 15],
            'revenue': [19.90, 26.85],
            'product_category': ['Soups', 'Soups']
        })
        
        self.daily_summary = self.df.groupby('date').agg({
            'units_sold': 'sum',
            'revenue': 'sum'
        }).reset_index()
        
        self.product_summary = self.df.groupby('product_name').agg({
            'units_sold': ['sum', 'mean'],
            'revenue': ['sum', 'mean']
        }).round(2)
        self.product_summary.columns = ['total_units', 'avg_units', 'total_revenue', 'avg_revenue']
        self.product_summary = self.product_summary.reset_index()
    
    def predict_daily_sales(self, product_name=None, days=7):
        """Fast daily sales prediction."""
        if product_name:
            # Filter for specific product
            product_data = self.df[self.df['product_name'].str.contains(product_name, case=False, na=False)]
            if product_data.empty:
                return {"error": f"No data found for product: {product_name}"}
            
            daily_data = product_data.groupby('date').agg({
                'units_sold': 'sum',
                'revenue': 'sum'
            }).reset_index()
        else:
            daily_data = self.daily_summary.copy()
        
        # Calculate recent trends
        recent_data = daily_data.tail(7)
        avg_units = recent_data['units_sold'].mean()
        avg_revenue = recent_data['revenue'].mean()
        
        # Simple prediction (10% growth assumption)
        predicted_units = avg_units * 1.1 * days
        predicted_revenue = avg_revenue * 1.1 * days
        
        return {
            "product": product_name or "All Products",
            "analysis_period": f"Last {len(recent_data)} days",
            "current_performance": {
                "avg_daily_units": round(avg_units, 2),
                "avg_daily_revenue": round(avg_revenue, 2)
            },
            "prediction": {
                f"next_{days}_days_units": round(predicted_units, 2),
                f"next_{days}_days_revenue": round(predicted_revenue, 2)
            }
        }
    
    def analyze_product_performance(self, product_name=None, category=None):
        """Fast product performance analysis."""
        if product_name:
            data = self.product_summary[self.product_summary['product_name'].str.contains(product_name, case=False, na=False)]
        elif category:
            data = self.product_summary[self.product_summary['product_category'].str.contains(category, case=False, na=False)]
        else:
            data = self.product_summary
        
        if data.empty:
            return {"error": f"No data found for: {product_name or category}"}
        
        # Get top performers
        top_products = data.nlargest(5, 'total_revenue')
        
        return {
            "filter": product_name or category or "All Products",
            "total_products": len(data),
            "top_performers": top_products.to_dict('records'),
            "summary": {
                "total_units": int(data['total_units'].sum()),
                "total_revenue": round(data['total_revenue'].sum(), 2),
                "avg_price": round(data['avg_price'].mean(), 2)
            }
        }
    
    def analyze_seasonal_trends(self, category=None):
        """Fast seasonal analysis."""
        if category:
            data = self.df[self.df['product_category'].str.contains(category, case=False, na=False)]
        else:
            data = self.df
        
        if 'month' not in data.columns:
            data['date'] = pd.to_datetime(data['date'])
            data['month'] = data['date'].dt.month
        
        monthly_data = data.groupby('month').agg({
            'units_sold': 'sum',
            'revenue': 'sum'
        })
        
        peak_month = monthly_data['revenue'].idxmax()
        low_month = monthly_data['revenue'].idxmin()
        
        return {
            "category": category or "All Categories",
            "peak_month": int(peak_month),
            "peak_revenue": round(monthly_data.loc[peak_month, 'revenue'], 2),
            "low_month": int(low_month),
            "low_revenue": round(monthly_data.loc[low_month, 'revenue'], 2),
            "monthly_data": monthly_data.to_dict('index')
        }

def main():
    """Main function for fast Campbell's analysis."""
    load_dotenv()
    
    if not os.getenv("OPENAI_API_KEY"):
        print("Error: OPENAI_API_KEY environment variable is required")
        return
    
    print("🥫 Fast Campbell's Sales Analysis")
    print("=" * 50)
    
    # Initialize fast analysis
    analyzer = FastCampbellsAnalysis()
    
    print("\nReady! Type 'quit' to exit.")
    print("Available commands:")
    print("- predict [product name] - Predict sales")
    print("- performance [product/category] - Analyze performance")
    print("- seasonal [category] - Analyze seasonal trends")
    print("=" * 50)
    
    while True:
        try:
            user_input = input("\nYou: ").strip().lower()
            
            if user_input in ['quit', 'exit', 'q']:
                print("Goodbye!")
                break
            
            if not user_input:
                continue
            
            # Parse commands
            if user_input.startswith('predict'):
                product = user_input.replace('predict', '').strip()
                if not product:
                    product = "Chicken Noodle Soup"
                
                print(f"\n🔮 Predicting sales for: {product}")
                result = analyzer.predict_daily_sales(product)
                
                if "error" in result:
                    print(f"❌ {result['error']}")
                else:
                    print(f"📊 Current Performance:")
                    print(f"   Daily Units: {result['current_performance']['avg_daily_units']}")
                    print(f"   Daily Revenue: ${result['current_performance']['avg_daily_revenue']}")
                    print(f"\n🔮 Next 7 Days Prediction:")
                    print(f"   Predicted Units: {result['prediction']['next_7_days_units']}")
                    print(f"   Predicted Revenue: ${result['prediction']['next_7_days_revenue']}")
            
            elif user_input.startswith('performance'):
                target = user_input.replace('performance', '').strip()
                if not target:
                    target = "Soups"
                
                print(f"\n📊 Analyzing performance for: {target}")
                result = analyzer.analyze_product_performance(target)
                
                if "error" in result:
                    print(f"❌ {result['error']}")
                else:
                    print(f"📈 Performance Summary:")
                    print(f"   Total Units: {result['summary']['total_units']:,}")
                    print(f"   Total Revenue: ${result['summary']['total_revenue']:,}")
                    print(f"   Average Price: ${result['summary']['avg_price']}")
            
            elif user_input.startswith('seasonal'):
                category = user_input.replace('seasonal', '').strip()
                if not category:
                    category = "Soups"
                
                print(f"\n🌡️ Analyzing seasonal trends for: {category}")
                result = analyzer.analyze_seasonal_trends(category)
                
                print(f"📈 Seasonal Analysis:")
                print(f"   Peak Month: {result['peak_month']}")
                print(f"   Peak Revenue: ${result['peak_revenue']:,}")
                print(f"   Low Month: {result['low_month']}")
                print(f"   Low Revenue: ${result['low_revenue']:,}")
            
            else:
                print("❓ Unknown command. Try: predict, performance, or seasonal")
        
        except KeyboardInterrupt:
            print("\n\nGoodbye!")
            break
        except Exception as e:
            print(f"\nError: {str(e)}")

if __name__ == "__main__":
    main()
