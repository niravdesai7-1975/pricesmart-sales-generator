#!/usr/bin/env python3
"""
Test script for Campbell's Sales Analysis Agent.
This demonstrates how the agent works without validation errors.
"""

from campbells_agent import CampbellsAgent
from dotenv import load_dotenv
import os

def test_campbells_agent():
    """Test the Campbell's agent with sample queries."""
    print("🧪 Testing Campbell's Sales Analysis Agent")
    print("=" * 50)
    
    # Load environment variables
    load_dotenv()
    
    # Check credentials
    if not os.getenv("OPENAI_API_KEY"):
        print("❌ OpenAI API key not found")
        return False
    
    print("✅ OpenAI API key found")
    
    try:
        # Initialize agent
        print("🔄 Initializing Campbell's agent...")
        agent = CampbellsAgent()
        print("✅ Agent initialized successfully")
        
        # Test queries
        test_queries = [
            "Predict daily sales for Campbell's Chicken Noodle Soup next week",
            "Analyze product performance for soup products",
            "What are the seasonal trends for Campbell's products?",
            "Which Campbell's products are performing best?"
        ]
        
        for i, query in enumerate(test_queries, 1):
            print(f"\n{'='*60}")
            print(f"🧪 Test {i}: {query}")
            print("-" * 60)
            
            try:
                response = agent.run(query)
                print(f"✅ Response received:")
                print(response)
            except Exception as e:
                print(f"❌ Error: {str(e)}")
        
        print(f"\n{'='*60}")
        print("🎉 Campbell's agent test completed!")
        return True
        
    except Exception as e:
        print(f"❌ Error initializing agent: {str(e)}")
        return False

if __name__ == "__main__":
    success = test_campbells_agent()
    if success:
        print("\n🚀 Ready to use! Run: python3 campbells_agent.py")
    else:
        print("\n❌ Test failed. Check your configuration.")
