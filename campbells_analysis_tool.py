#!/usr/bin/env python3
"""
Campbell's Data Analysis Tool for SageMaker Agent.
This tool can analyze Campbell's sales data without requiring real SageMaker endpoints.
"""

import pandas as pd
import numpy as np
from typing import Any, Dict, Optional, Type
from pydantic import BaseModel, Field, ConfigDict
from langchain.tools import BaseTool
from langchain.callbacks.manager import CallbackManagerForToolRun
import json
import os

class CampbellsAnalysisInput(BaseModel):
    """Input for Campbell's analysis tool."""
    analysis_type: str = Field(description="Type of analysis: 'daily_sales', 'product_performance', 'seasonal_analysis', 'prediction'")
    product_name: Optional[str] = Field(default=None, description="Specific product name to analyze")
    category: Optional[str] = Field(default=None, description="Product category to analyze")
    date_range: Optional[str] = Field(default="next_7_days", description="Date range for analysis")
    store_id: Optional[str] = Field(default=None, description="Specific store to analyze")

class CampbellsAnalysisTool(BaseTool):
    """Tool for analyzing Campbell's sales data."""
    
    name: str = "campbells_analysis"
    description: str = (
        "Analyze Campbell's sales data for predictions and insights. "
        "Use this tool to predict sales, analyze product performance, and generate business insights. "
        "Available analysis types: daily_sales, product_performance, seasonal_analysis, prediction"
    )
    args_schema: Type[BaseModel] = CampbellsAnalysisInput
    
    model_config = ConfigDict(extra="allow")
    
    def __init__(self, data_file: str = "campbells_sales_historical.csv", **kwargs):
        super().__init__(**kwargs)
        self.data_file = data_file
        self.df = None
        self._load_data()
    
    def _load_data(self):
        """Load Campbell's sales data."""
        try:
            if os.path.exists(self.data_file):
                self.df = pd.read_csv(self.data_file)
                print(f"✅ Loaded Campbell's data: {len(self.df):,} records")
            else:
                print(f"⚠️ Data file {self.data_file} not found. Using sample data.")
                self.df = self._create_sample_data()
        except Exception as e:
            print(f"❌ Error loading data: {e}")
            self.df = self._create_sample_data()
    
    def _create_sample_data(self):
        """Create sample data if file not found."""
        return pd.DataFrame({
            'date': ['2024-09-01', '2024-09-02', '2024-09-03'],
            'product_name': ['Campbell\'s Chicken Noodle Soup', 'Campbell\'s Tomato Soup', 'Campbell\'s Cream of Mushroom Soup'],
            'units_sold': [10, 15, 8],
            'revenue': [19.90, 26.85, 15.12],
            'product_category': ['Soups', 'Soups', 'Soups']
        })
    
    def _run(
        self,
        analysis_type: str,
        product_name: Optional[str] = None,
        category: Optional[str] = None,
        date_range: str = "next_7_days",
        store_id: Optional[str] = None,
        run_manager: Optional[CallbackManagerForToolRun] = None,
    ) -> str:
        """Analyze Campbell's sales data."""
        try:
            if self.df is None:
                return "Error: No data available for analysis."
            
            if analysis_type == "daily_sales":
                return self._analyze_daily_sales(product_name, date_range, store_id)
            elif analysis_type == "product_performance":
                return self._analyze_product_performance(product_name, category)
            elif analysis_type == "seasonal_analysis":
                return self._analyze_seasonal_patterns(category)
            elif analysis_type == "prediction":
                return self._make_prediction(product_name, category, date_range)
            else:
                return f"Unknown analysis type: {analysis_type}. Available types: daily_sales, product_performance, seasonal_analysis, prediction"
                
        except Exception as e:
            return f"Error in Campbell's analysis: {str(e)}"
    
    def _analyze_daily_sales(self, product_name: Optional[str], date_range: str, store_id: Optional[str]) -> str:
        """Analyze daily sales patterns."""
        df = self.df.copy()
        
        # Filter by product if specified
        if product_name:
            df = df[df['product_name'].str.contains(product_name, case=False, na=False)]
        
        # Filter by store if specified
        if store_id:
            df = df[df['store_id'] == store_id]
        
        # Group by date and calculate daily metrics
        daily_sales = df.groupby('date').agg({
            'units_sold': 'sum',
            'revenue': 'sum',
            'product_name': 'count'
        }).reset_index()
        
        daily_sales.columns = ['date', 'total_units', 'total_revenue', 'product_varieties']
        
        # Calculate averages
        avg_daily_units = daily_sales['total_units'].mean()
        avg_daily_revenue = daily_sales['total_revenue'].mean()
        
        # Get recent trends
        recent_data = daily_sales.tail(7)
        trend_units = recent_data['total_units'].mean()
        trend_revenue = recent_data['total_revenue'].mean()
        
        # Generate prediction for next 7 days
        prediction_units = trend_units * 1.1  # 10% growth assumption
        prediction_revenue = trend_revenue * 1.1
        
        result = {
            "analysis_type": "daily_sales",
            "product_filter": product_name or "All Products",
            "store_filter": store_id or "All Stores",
            "date_range": date_range,
            "current_performance": {
                "avg_daily_units": round(avg_daily_units, 2),
                "avg_daily_revenue": round(avg_daily_revenue, 2)
            },
            "recent_trends": {
                "last_7_days_avg_units": round(trend_units, 2),
                "last_7_days_avg_revenue": round(trend_revenue, 2)
            },
            "prediction": {
                "next_7_days_predicted_units": round(prediction_units, 2),
                "next_7_days_predicted_revenue": round(prediction_revenue, 2)
            },
            "insights": [
                f"Average daily sales: {round(avg_daily_units, 0)} units, ${round(avg_daily_revenue, 2)} revenue",
                f"Recent trend shows {round(trend_units, 0)} units per day",
                f"Predicted next 7 days: {round(prediction_units, 0)} units, ${round(prediction_revenue, 2)} revenue"
            ]
        }
        
        return json.dumps(result, indent=2)
    
    def _analyze_product_performance(self, product_name: Optional[str], category: Optional[str]) -> str:
        """Analyze product performance."""
        df = self.df.copy()
        
        # Filter by product or category
        if product_name:
            df = df[df['product_name'].str.contains(product_name, case=False, na=False)]
        elif category:
            df = df[df['product_category'].str.contains(category, case=False, na=False)]
        
        if df.empty:
            return f"No data found for product: {product_name or category}"
        
        # Calculate performance metrics
        performance = df.groupby('product_name').agg({
            'units_sold': ['sum', 'mean', 'std'],
            'revenue': ['sum', 'mean', 'std'],
            'unit_price': 'mean',
            'is_promotion': 'mean'
        }).round(2)
        
        # Flatten column names
        performance.columns = ['total_units', 'avg_units', 'std_units', 
                              'total_revenue', 'avg_revenue', 'std_revenue', 
                              'avg_price', 'promotion_rate']
        
        # Get top performers
        top_products = performance.nlargest(5, 'total_revenue')
        
        result = {
            "analysis_type": "product_performance",
            "filter": product_name or category or "All Products",
            "total_products_analyzed": len(performance),
            "top_performers": top_products.to_dict('index'),
            "summary": {
                "total_units_sold": int(performance['total_units'].sum()),
                "total_revenue": round(performance['total_revenue'].sum(), 2),
                "avg_price": round(performance['avg_price'].mean(), 2),
                "promotion_rate": round(performance['promotion_rate'].mean(), 2)
            }
        }
        
        return json.dumps(result, indent=2)
    
    def _analyze_seasonal_patterns(self, category: Optional[str]) -> str:
        """Analyze seasonal patterns."""
        df = self.df.copy()
        
        if category:
            df = df[df['product_category'].str.contains(category, case=False, na=False)]
        
        # Add month column if not exists
        if 'month' not in df.columns:
            df['date'] = pd.to_datetime(df['date'])
            df['month'] = df['date'].dt.month
        
        # Group by month and category
        seasonal = df.groupby(['month', 'product_category']).agg({
            'units_sold': 'sum',
            'revenue': 'sum'
        }).reset_index()
        
        # Calculate seasonal trends
        monthly_totals = seasonal.groupby('month').agg({
            'units_sold': 'sum',
            'revenue': 'sum'
        })
        
        # Identify peak and low months
        peak_month = monthly_totals['revenue'].idxmax()
        low_month = monthly_totals['revenue'].idxmin()
        
        result = {
            "analysis_type": "seasonal_analysis",
            "category_filter": category or "All Categories",
            "monthly_performance": monthly_totals.to_dict('index'),
            "seasonal_insights": {
                "peak_month": int(peak_month),
                "peak_revenue": round(monthly_totals.loc[peak_month, 'revenue'], 2),
                "low_month": int(low_month),
                "low_revenue": round(monthly_totals.loc[low_month, 'revenue'], 2),
                "seasonal_variation": round((monthly_totals['revenue'].max() - monthly_totals['revenue'].min()) / monthly_totals['revenue'].mean() * 100, 1)
            }
        }
        
        return json.dumps(result, indent=2)
    
    def _make_prediction(self, product_name: Optional[str], category: Optional[str], date_range: str) -> str:
        """Make predictions based on historical data."""
        df = self.df.copy()
        
        # Filter data
        if product_name:
            df = df[df['product_name'].str.contains(product_name, case=False, na=False)]
        elif category:
            df = df[df['product_category'].str.contains(category, case=False, na=False)]
        
        if df.empty:
            return f"No data found for prediction: {product_name or category}"
        
        # Calculate recent performance
        recent_performance = df.groupby('date').agg({
            'units_sold': 'sum',
            'revenue': 'sum'
        }).tail(30)  # Last 30 days
        
        # Calculate trends
        units_trend = recent_performance['units_sold'].pct_change().mean()
        revenue_trend = recent_performance['revenue'].pct_change().mean()
        
        # Make predictions
        last_units = recent_performance['units_sold'].iloc[-1]
        last_revenue = recent_performance['revenue'].iloc[-1]
        
        predicted_units = last_units * (1 + units_trend)
        predicted_revenue = last_revenue * (1 + revenue_trend)
        
        result = {
            "analysis_type": "prediction",
            "target": product_name or category or "All Products",
            "date_range": date_range,
            "historical_performance": {
                "last_30_days_avg_units": round(recent_performance['units_sold'].mean(), 2),
                "last_30_days_avg_revenue": round(recent_performance['revenue'].mean(), 2),
                "units_trend": round(units_trend * 100, 2),
                "revenue_trend": round(revenue_trend * 100, 2)
            },
            "predictions": {
                "predicted_daily_units": round(predicted_units, 2),
                "predicted_daily_revenue": round(predicted_revenue, 2),
                "confidence": "Medium" if abs(units_trend) < 0.1 else "High"
            }
        }
        
        return json.dumps(result, indent=2)
    
    async def _arun(
        self,
        analysis_type: str,
        product_name: Optional[str] = None,
        category: Optional[str] = None,
        date_range: str = "next_7_days",
        store_id: Optional[str] = None,
        run_manager: Optional[CallbackManagerForToolRun] = None,
    ) -> str:
        """Async version of the tool."""
        return self._run(analysis_type, product_name, category, date_range, store_id, run_manager)
