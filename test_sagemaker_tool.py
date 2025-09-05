"""
Tests for SageMaker tool functionality.
"""

import pytest
from unittest.mock import Mock, patch
from sagemaker_tool import SageMakerTool, SageMakerToolInput


class TestSageMakerTool:
    """Test cases for SageMakerTool."""
    
    def test_tool_initialization(self):
        """Test tool initialization."""
        tool = SageMakerTool(region_name="us-west-2")
        assert tool.name == "sagemaker_endpoint"
        assert tool.description is not None
        assert tool.region_name == "us-west-2"
    
    def test_input_schema(self):
        """Test input schema validation."""
        input_data = {
            "endpoint_name": "test-endpoint",
            "payload": {"text": "Hello world"},
            "content_type": "application/json"
        }
        
        schema = SageMakerToolInput(**input_data)
        assert schema.endpoint_name == "test-endpoint"
        assert schema.payload == {"text": "Hello world"}
        assert schema.content_type == "application/json"
    
    def test_input_schema_defaults(self):
        """Test input schema with defaults."""
        input_data = {
            "endpoint_name": "test-endpoint",
            "payload": {"text": "Hello world"}
        }
        
        schema = SageMakerToolInput(**input_data)
        assert schema.content_type == "application/json"
    
    @patch('boto3.client')
    def test_tool_execution_success(self, mock_boto3):
        """Test successful tool execution."""
        # Mock the SageMaker runtime client
        mock_client = Mock()
        mock_response = {
            'Body': Mock()
        }
        mock_response['Body'].read.return_value = b'{"result": "success"}'
        mock_client.invoke_endpoint.return_value = mock_response
        mock_boto3.return_value = mock_client
        
        tool = SageMakerTool(region_name="us-east-1")
        
        result = tool._run(
            endpoint_name="test-endpoint",
            payload={"text": "Hello world"},
            content_type="application/json"
        )
        
        assert "success" in result
        mock_client.invoke_endpoint.assert_called_once()
    
    @patch('boto3.client')
    def test_tool_execution_error(self, mock_boto3):
        """Test tool execution with error."""
        # Mock the SageMaker runtime client to raise an exception
        mock_client = Mock()
        mock_client.invoke_endpoint.side_effect = Exception("Endpoint not found")
        mock_boto3.return_value = mock_client
        
        tool = SageMakerTool(region_name="us-east-1")
        
        result = tool._run(
            endpoint_name="nonexistent-endpoint",
            payload={"text": "Hello world"}
        )
        
        assert "Error invoking SageMaker endpoint" in result
        assert "Endpoint not found" in result


if __name__ == "__main__":
    pytest.main([__file__])
