#!/usr/bin/env python3
"""
Demo script for SageMaker Endpoint as Tool.
This script demonstrates the basic functionality without requiring actual SageMaker endpoints.
"""

import os
import sys
from unittest.mock import Mock, patch
from sagemaker_tool import SageMakerTool
from agent import SageMakerAgent


def demo_tool_usage():
    """Demonstrate direct tool usage."""
    print("=== SageMaker Tool Demo ===")
    print("1. Direct Tool Usage")
    print("-" * 30)
    
    # Create a tool instance
    tool = SageMakerTool(region_name="us-east-1")
    
    print(f"Tool name: {tool.name}")
    print(f"Tool description: {tool.description}")
    print(f"Region: {tool.region_name}")
    
    # Mock the SageMaker client for demo
    mock_client = Mock()
    mock_response = {
        'Body': Mock()
    }
    mock_response['Body'].read.return_value = b'{"predictions": [0.8, 0.2], "confidence": 0.95}'
    mock_client.invoke_endpoint.return_value = mock_response
    
    # Patch the boto3 client
    with patch('boto3.client', return_value=mock_client):
        # Test the tool
        result = tool._run(
            endpoint_name="demo-endpoint",
            payload={"text": "This is a demo text for classification"},
            content_type="application/json"
        )
        
        print(f"\nTool execution result:")
        print(result)
    
    print("\n" + "=" * 50)


def demo_agent_usage():
    """Demonstrate agent usage with mocked endpoints."""
    print("2. Agent Usage Demo")
    print("-" * 30)
    
    # Mock environment variables
    with patch.dict(os.environ, {
        'OPENAI_API_KEY': 'demo-key',
        'SAGEMAKER_ENDPOINTS': 'demo-endpoint-1,demo-endpoint-2'
    }):
        # Mock the OpenAI client
        with patch('langchain_openai.ChatOpenAI') as mock_openai:
            mock_llm = Mock()
            mock_llm.invoke.return_value.content = "I'll use the SageMaker endpoint to analyze your data."
            mock_openai.return_value = mock_llm
            
            # Create agent
            agent = SageMakerAgent(
                model_name="gpt-3.5-turbo",
                sagemaker_endpoints=["demo-endpoint-1", "demo-endpoint-2"]
            )
            
            print(f"Agent initialized with endpoints: {agent.sagemaker_endpoints}")
            print(f"Number of tools: {len(agent.tools)}")
            
            # Mock the tool execution
            with patch.object(agent.tools[0], '_run') as mock_tool_run:
                mock_tool_run.return_value = '{"result": "Classification: Positive (confidence: 0.85)"}'
                
                # Test agent query
                query = "Analyze this text: 'I love this product!'"
                print(f"\nQuery: {query}")
                
                try:
                    response = agent.run(query)
                    print(f"Agent Response: {response}")
                except Exception as e:
                    print(f"Note: This demo requires actual OpenAI API key for full functionality")
                    print(f"Error: {str(e)}")
    
    print("\n" + "=" * 50)


def demo_input_schema():
    """Demonstrate input schema validation."""
    print("3. Input Schema Demo")
    print("-" * 30)
    
    from sagemaker_tool import SageMakerToolInput
    
    # Valid input
    valid_input = {
        "endpoint_name": "my-model-endpoint",
        "payload": {"features": [1.0, 2.0, 3.0]},
        "content_type": "application/json"
    }
    
    try:
        schema = SageMakerToolInput(**valid_input)
        print("✓ Valid input accepted:")
        print(f"  Endpoint: {schema.endpoint_name}")
        print(f"  Payload: {schema.payload}")
        print(f"  Content Type: {schema.content_type}")
    except Exception as e:
        print(f"✗ Error with valid input: {e}")
    
    # Invalid input (missing required field)
    invalid_input = {
        "payload": {"features": [1.0, 2.0, 3.0]}
        # Missing endpoint_name
    }
    
    try:
        schema = SageMakerToolInput(**invalid_input)
        print("✗ Invalid input was accepted (unexpected)")
    except Exception as e:
        print(f"✓ Invalid input correctly rejected: {e}")
    
    print("\n" + "=" * 50)


def demo_error_handling():
    """Demonstrate error handling."""
    print("4. Error Handling Demo")
    print("-" * 30)
    
    tool = SageMakerTool(region_name="us-east-1")
    
    # Mock client that raises an exception
    mock_client = Mock()
    mock_client.invoke_endpoint.side_effect = Exception("Endpoint not found")
    
    with patch('boto3.client', return_value=mock_client):
        result = tool._run(
            endpoint_name="nonexistent-endpoint",
            payload={"data": "test"}
        )
        
        print("Error handling result:")
        print(result)
        print("✓ Error was properly caught and returned as string")
    
    print("\n" + "=" * 50)


def main():
    """Run all demos."""
    print("SageMaker Endpoint as Tool - Demo")
    print("=" * 50)
    print("This demo shows the basic functionality of the SageMaker tool.")
    print("Note: Some features require actual AWS credentials and SageMaker endpoints.")
    print()
    
    try:
        demo_tool_usage()
        demo_agent_usage()
        demo_input_schema()
        demo_error_handling()
        
        print("\n🎉 Demo completed successfully!")
        print("\nNext steps:")
        print("1. Set up your .env file with actual credentials")
        print("2. Deploy SageMaker endpoints using deploy_example.py")
        print("3. Run the main application with: python3 main.py")
        
    except Exception as e:
        print(f"\n❌ Demo failed with error: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    main()
