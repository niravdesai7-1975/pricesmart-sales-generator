"""
Main application for SageMaker Endpoint as Tool.
This provides a simple CLI interface to interact with the agent.
"""

import os
import sys
from dotenv import load_dotenv
from agent import SageMakerAgent


def main():
    """Main function to run the application."""
    # Load environment variables
    load_dotenv()
    
    # Check for required environment variables
    if not os.getenv("OPENAI_API_KEY"):
        print("Error: OPENAI_API_KEY environment variable is required")
        print("Please set it in your .env file or environment")
        sys.exit(1)
    
    # Get SageMaker endpoints from environment or use defaults
    endpoints = os.getenv("SAGEMAKER_ENDPOINTS", "").split(",")
    endpoints = [ep.strip() for ep in endpoints if ep.strip()]
    
    if not endpoints:
        print("No SageMaker endpoints configured.")
        print("Set SAGEMAKER_ENDPOINTS environment variable with comma-separated endpoint names")
        print("Example: SAGEMAKER_ENDPOINTS=my-model-endpoint,another-endpoint")
        sys.exit(1)
    
    # Initialize the agent
    print(f"Initializing agent with endpoints: {', '.join(endpoints)}")
    agent = SageMakerAgent(
        model_name=os.getenv("OPENAI_MODEL", "gpt-3.5-turbo"),
        temperature=float(os.getenv("OPENAI_TEMPERATURE", "0.0")),
        region_name=os.getenv("AWS_REGION", "us-east-1"),
        sagemaker_endpoints=endpoints
    )
    
    print("\nSageMaker Agent is ready! Type 'quit' to exit.")
    print("=" * 50)
    
    # Interactive loop
    while True:
        try:
            user_input = input("\nYou: ").strip()
            
            if user_input.lower() in ['quit', 'exit', 'q']:
                print("Goodbye!")
                break
            
            if not user_input:
                continue
            
            print("\nAgent: ", end="")
            response = agent.run(user_input)
            print(response)
            
        except KeyboardInterrupt:
            print("\n\nGoodbye!")
            break
        except Exception as e:
            print(f"\nError: {str(e)}")


if __name__ == "__main__":
    main()
