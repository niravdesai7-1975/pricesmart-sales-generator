#!/usr/bin/env python3
"""
Simple Campbell's Sales Analysis Agent.
This works without the validation errors.
"""

import os
from dotenv import load_dotenv
from campbells_analysis_tool import CampbellsAnalysisTool
import json

def main():
    """Main function to run the simple Campbell's agent."""
    # Load environment variables
    load_dotenv()
    
    # Check for required environment variables
    if not os.getenv("OPENAI_API_KEY"):
        print("Error: OPENAI_API_KEY environment variable is required")
        print("Please set it in your .env file or environment")
        return
    
    # Initialize the analysis tool
    print("🥫 Initializing Campbell's Sales Analysis Tool...")
    tool = CampbellsAnalysisTool()
    
    print("\nCampbell's Analysis Tool is ready! Type 'quit' to exit.")
    print("=" * 60)
    print("Available analysis types:")
    print("- daily_sales: Predict daily sales")
    print("- product_performance: Analyze product performance")
    print("- seasonal_analysis: Analyze seasonal trends")
    print("- prediction: Make predictions")
    print("=" * 60)
    
    # Interactive loop
    while True:
        try:
            user_input = input("\nYou: ").strip()
            
            if user_input.lower() in ['quit', 'exit', 'q']:
                print("Goodbye!")
                break
            
            if not user_input:
                continue
            
            # Parse the user input and determine analysis type
            analysis_type = "daily_sales"  # Default
            product_name = None
            category = None
            
            # Simple keyword detection
            if "chicken noodle" in user_input.lower():
                product_name = "Chicken Noodle Soup"
            elif "tomato" in user_input.lower():
                product_name = "Tomato Soup"
            elif "soup" in user_input.lower():
                category = "Soups"
            elif "performance" in user_input.lower():
                analysis_type = "product_performance"
            elif "seasonal" in user_input.lower() or "season" in user_input.lower():
                analysis_type = "seasonal_analysis"
            elif "predict" in user_input.lower():
                analysis_type = "prediction"
            
            print(f"\n🔍 Analyzing: {analysis_type}")
            if product_name:
                print(f"📦 Product: {product_name}")
            if category:
                print(f"📂 Category: {category}")
            
            # Run the analysis
            result = tool._run(
                analysis_type=analysis_type,
                product_name=product_name,
                category=category
            )
            
            # Parse and display the result nicely
            try:
                result_data = json.loads(result)
                print(f"\n📊 Analysis Results:")
                print("-" * 40)
                
                if analysis_type == "daily_sales":
                    perf = result_data.get("current_performance", {})
                    pred = result_data.get("prediction", {})
                    print(f"📈 Current Performance:")
                    print(f"   Daily Units: {perf.get('avg_daily_units', 'N/A')}")
                    print(f"   Daily Revenue: ${perf.get('avg_daily_revenue', 'N/A')}")
                    print(f"\n🔮 Prediction (Next 7 Days):")
                    print(f"   Predicted Units: {pred.get('next_7_days_predicted_units', 'N/A')}")
                    print(f"   Predicted Revenue: ${pred.get('next_7_days_predicted_revenue', 'N/A')}")
                
                elif analysis_type == "product_performance":
                    summary = result_data.get("summary", {})
                    print(f"📊 Product Performance Summary:")
                    print(f"   Total Units Sold: {summary.get('total_units_sold', 'N/A'):,}")
                    print(f"   Total Revenue: ${summary.get('total_revenue', 'N/A'):,}")
                    print(f"   Average Price: ${summary.get('avg_price', 'N/A')}")
                    print(f"   Promotion Rate: {summary.get('promotion_rate', 'N/A'):.1%}")
                
                elif analysis_type == "seasonal_analysis":
                    insights = result_data.get("seasonal_insights", {})
                    print(f"🌡️ Seasonal Analysis:")
                    print(f"   Peak Month: {insights.get('peak_month', 'N/A')}")
                    print(f"   Peak Revenue: ${insights.get('peak_revenue', 'N/A'):,}")
                    print(f"   Low Month: {insights.get('low_month', 'N/A')}")
                    print(f"   Seasonal Variation: {insights.get('seasonal_variation', 'N/A')}%")
                
                elif analysis_type == "prediction":
                    hist = result_data.get("historical_performance", {})
                    pred = result_data.get("predictions", {})
                    print(f"📈 Historical Performance:")
                    print(f"   Last 30 Days Avg Units: {hist.get('last_30_days_avg_units', 'N/A')}")
                    print(f"   Last 30 Days Avg Revenue: ${hist.get('last_30_days_avg_revenue', 'N/A')}")
                    print(f"   Units Trend: {hist.get('units_trend', 'N/A')}%")
                    print(f"\n🔮 Predictions:")
                    print(f"   Predicted Daily Units: {pred.get('predicted_daily_units', 'N/A')}")
                    print(f"   Predicted Daily Revenue: ${pred.get('predicted_daily_revenue', 'N/A')}")
                    print(f"   Confidence: {pred.get('confidence', 'N/A')}")
                
            except json.JSONDecodeError:
                print(f"\n📊 Analysis Results:")
                print("-" * 40)
                print(result)
            
        except KeyboardInterrupt:
            print("\n\nGoodbye!")
            break
        except Exception as e:
            print(f"\nError: {str(e)}")

if __name__ == "__main__":
    main()
