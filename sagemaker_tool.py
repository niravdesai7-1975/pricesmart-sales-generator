"""
SageMaker Endpoint as Tool Implementation
This module provides a LangChain tool that can invoke SageMaker endpoints.
"""

import json
import boto3
from typing import Any, Dict, Optional, Type
from pydantic import BaseModel, Field, ConfigDict
from langchain.tools import BaseTool
from langchain.callbacks.manager import CallbackManagerForToolRun


class SageMakerToolInput(BaseModel):
    """Input for SageMaker tool."""
    endpoint_name: str = Field(description="Name of the SageMaker endpoint to invoke")
    payload: Dict[str, Any] = Field(description="Payload to send to the endpoint")
    content_type: str = Field(default="application/json", description="Content type of the payload")


class SageMakerTool(BaseTool):
    """Tool for invoking SageMaker endpoints."""
    
    name: str = "sagemaker_endpoint"
    description: str = (
        "Invoke a SageMaker endpoint with the given payload. "
        "Use this tool when you need to run inference on a deployed SageMaker model."
    )
    args_schema: Type[BaseModel] = SageMakerToolInput
    region_name: str = "us-east-1"
    
    model_config = ConfigDict(extra="allow")
    
    def __init__(self, region_name: str = "us-east-1", **kwargs):
        super().__init__(**kwargs)
        self.region_name = region_name
        self.sagemaker_runtime = boto3.client('sagemaker-runtime', region_name=region_name)
    
    def _run(
        self,
        endpoint_name: str,
        payload: Dict[str, Any],
        content_type: str = "application/json",
        run_manager: Optional[CallbackManagerForToolRun] = None,
    ) -> str:
        """Invoke the SageMaker endpoint with the given payload."""
        try:
            # Convert payload to JSON string
            payload_json = json.dumps(payload)
            
            # Invoke the endpoint
            response = self.sagemaker_runtime.invoke_endpoint(
                EndpointName=endpoint_name,
                ContentType=content_type,
                Body=payload_json
            )
            
            # Read the response
            result = response['Body'].read().decode('utf-8')
            
            # Try to parse as JSON, fallback to string if not valid JSON
            try:
                result_json = json.loads(result)
                return json.dumps(result_json, indent=2)
            except json.JSONDecodeError:
                return result
                
        except Exception as e:
            return f"Error invoking SageMaker endpoint: {str(e)}"
    
    async def _arun(
        self,
        endpoint_name: str,
        payload: Dict[str, Any],
        content_type: str = "application/json",
        run_manager: Optional[CallbackManagerForToolRun] = None,
    ) -> str:
        """Async version of the tool."""
        # For now, just call the sync version
        # In a real implementation, you might want to use async boto3
        return self._run(endpoint_name, payload, content_type, run_manager)
