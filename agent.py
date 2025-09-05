"""
Agent implementation using SageMaker endpoint as a tool.
"""

import os
from typing import List, Optional
from langchain.agents import AgentExecutor, create_tool_calling_agent
from langchain.tools import Tool
from langchain_openai import ChatOpenAI
from langchain.prompts import ChatPromptTemplate
from sagemaker_tool import SageMakerTool


class SageMakerAgent:
    """Agent that can use SageMaker endpoints as tools."""
    
    def __init__(
        self,
        model_name: str = "gpt-3.5-turbo",
        temperature: float = 0.0,
        region_name: str = "us-east-1",
        sagemaker_endpoints: Optional[List[str]] = None
    ):
        self.model_name = model_name
        self.temperature = temperature
        self.region_name = region_name
        self.sagemaker_endpoints = sagemaker_endpoints or []
        
        # Initialize the LLM
        self.llm = ChatOpenAI(
            model=model_name,
            temperature=temperature,
            openai_api_key=os.getenv("OPENAI_API_KEY")
        )
        
        # Create tools
        self.tools = self._create_tools()
        
        # Create the agent
        self.agent = self._create_agent()
    
    def _create_tools(self) -> List[Tool]:
        """Create the tools available to the agent."""
        tools = []
        
        # Add SageMaker tool for each endpoint
        for endpoint in self.sagemaker_endpoints:
            sagemaker_tool = SageMakerTool(region_name=self.region_name)
            tools.append(sagemaker_tool)
        
        return tools
    
    def _create_agent(self) -> AgentExecutor:
        """Create the agent with tools."""
        # Define the prompt template
        prompt = ChatPromptTemplate.from_messages([
            ("system", """You are a helpful AI assistant that can use SageMaker endpoints to perform various tasks.
            
            Available SageMaker endpoints: {endpoints}
            
            When you need to run inference on a model, use the sagemaker_endpoint tool with:
            - endpoint_name: The name of the SageMaker endpoint
            - payload: The input data for the model
            - content_type: The content type (usually "application/json")
            
            Always provide clear explanations of what you're doing and interpret the results."""),
            ("user", "{input}"),
            ("placeholder", "{agent_scratchpad}")
        ])
        
        # Create the agent
        agent = create_tool_calling_agent(self.llm, self.tools, prompt)
        
        # Create the agent executor
        agent_executor = AgentExecutor(
            agent=agent,
            tools=self.tools,
            verbose=True,
            handle_parsing_errors=True
        )
        
        return agent_executor
    
    def run(self, query: str) -> str:
        """Run the agent with the given query."""
        endpoints_str = ", ".join(self.sagemaker_endpoints) if self.sagemaker_endpoints else "None"
        
        result = self.agent.invoke({
            "input": query,
            "endpoints": endpoints_str
        })
        
        return result["output"]
    
    def add_endpoint(self, endpoint_name: str):
        """Add a new SageMaker endpoint to the agent."""
        if endpoint_name not in self.sagemaker_endpoints:
            self.sagemaker_endpoints.append(endpoint_name)
            # Recreate tools and agent with the new endpoint
            self.tools = self._create_tools()
            self.agent = self._create_agent()
