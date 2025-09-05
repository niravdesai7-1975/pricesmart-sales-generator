"""
Example usage of SageMaker Endpoint as Tool.
This script demonstrates how to use the SageMaker agent.
"""

import os
from dotenv import load_dotenv
from agent import SageMakerAgent


def example_text_classification():
    """Example: Text classification using SageMaker endpoint."""
    print("=== Text Classification Example ===")
    
    # Initialize agent with a text classification endpoint
    agent = SageMakerAgent(
        model_name="gpt-3.5-turbo",
        sagemaker_endpoints=["text-classification-endpoint"]
    )
    
    # Example query
    query = """
    I have some text that I need to classify. 
    Please use the text classification endpoint to analyze this text: 
    "I love this product! It's amazing and works perfectly."
    """
    
    print(f"Query: {query}")
    print("\nAgent Response:")
    response = agent.run(query)
    print(response)


def example_sentiment_analysis():
    """Example: Sentiment analysis using SageMaker endpoint."""
    print("\n=== Sentiment Analysis Example ===")
    
    # Initialize agent with a sentiment analysis endpoint
    agent = SageMakerAgent(
        model_name="gpt-3.5-turbo",
        sagemaker_endpoints=["sentiment-analysis-endpoint"]
    )
    
    # Example query
    query = """
    Analyze the sentiment of these customer reviews:
    1. "This product is terrible, I hate it!"
    2. "Amazing quality, highly recommended!"
    3. "It's okay, nothing special."
    """
    
    print(f"Query: {query}")
    print("\nAgent Response:")
    response = agent.run(query)
    print(response)


def example_custom_model():
    """Example: Using a custom model endpoint."""
    print("\n=== Custom Model Example ===")
    
    # Initialize agent with multiple endpoints
    agent = SageMakerAgent(
        model_name="gpt-3.5-turbo",
        sagemaker_endpoints=[
            "custom-model-endpoint-1",
            "custom-model-endpoint-2"
        ]
    )
    
    # Example query
    query = """
    I have some data that needs to be processed. 
    Please use the appropriate SageMaker endpoint to analyze this data:
    {"feature1": 1.5, "feature2": 2.3, "feature3": 0.8}
    """
    
    print(f"Query: {query}")
    print("\nAgent Response:")
    response = agent.run(query)
    print(response)


def main():
    """Run all examples."""
    # Load environment variables
    load_dotenv()
    
    # Check if OpenAI API key is set
    if not os.getenv("OPENAI_API_KEY"):
        print("Error: OPENAI_API_KEY environment variable is required")
        print("Please set it in your .env file or environment")
        return
    
    print("SageMaker Endpoint as Tool - Examples")
    print("=" * 50)
    
    try:
        # Run examples
        example_text_classification()
        example_sentiment_analysis()
        example_custom_model()
        
        print("\n" + "=" * 50)
        print("Examples completed successfully!")
        print("\nNote: These examples assume you have SageMaker endpoints deployed.")
        print("Update the endpoint names in the examples to match your actual endpoints.")
        
    except Exception as e:
        print(f"Error running examples: {str(e)}")
        print("Make sure your SageMaker endpoints are deployed and accessible.")


if __name__ == "__main__":
    main()
