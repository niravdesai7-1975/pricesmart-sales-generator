#!/usr/bin/env python3
"""
Test script to verify the agent works without interactive loop.
"""

import os
from dotenv import load_dotenv
from agent import SageMakerAgent

def test_agent():
    """Test the agent with a simple query."""
    print("🧪 Testing SageMaker Agent")
    print("=" * 40)
    
    # Load environment variables
    load_dotenv()
    
    # Check credentials
    if not os.getenv("OPENAI_API_KEY"):
        print("❌ OpenAI API key not found")
        return False
    
    print("✅ OpenAI API key found")
    
    try:
        # Initialize agent
        print("🔄 Initializing agent...")
        agent = SageMakerAgent(
            model_name="gpt-3.5-turbo",
            sagemaker_endpoints=["demo-endpoint-1", "demo-endpoint-2"]
        )
        print("✅ Agent initialized successfully")
        
        # Test with a simple query
        print("🔄 Testing with simple query...")
        query = "Hello, what can you help me with?"
        response = agent.run(query)
        
        print("✅ Agent response received:")
        print(f"Query: {query}")
        print(f"Response: {response}")
        
        return True
        
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return False

if __name__ == "__main__":
    success = test_agent()
    if success:
        print("\n🎉 Agent test completed successfully!")
    else:
        print("\n❌ Agent test failed!")
