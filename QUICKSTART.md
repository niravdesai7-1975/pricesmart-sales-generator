# Quick Start Guide

## SageMaker Endpoint as Tool

This application allows you to use Amazon SageMaker endpoints as tools in LangChain agents, enabling AI agents to dynamically invoke machine learning models for various tasks.

## 🚀 Quick Setup

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Set Up Environment
```bash
cp env_example.txt .env
# Edit .env with your actual credentials
```

### 3. Run Demo
```bash
python3 demo.py
```

### 4. Run Main Application
```bash
python3 main.py
```

## 📁 Project Structure

```
sagemaker-endpoint-tool/
├── sagemaker_tool.py      # Core SageMaker tool implementation
├── agent.py               # LangChain agent with SageMaker tools
├── main.py                # CLI application
├── demo.py                # Demo script
├── deploy_example.py      # Example SageMaker deployment
├── test_sagemaker_tool.py # Unit tests
├── requirements.txt       # Python dependencies
├── setup.py              # Package setup
├── README.md             # Full documentation
└── QUICKSTART.md         # This file
```

## 🔧 Configuration

### Environment Variables (.env)
```env
# OpenAI API Configuration
OPENAI_API_KEY=your_openai_api_key_here
OPENAI_MODEL=gpt-3.5-turbo
OPENAI_TEMPERATURE=0.0

# AWS Configuration
AWS_REGION=us-east-1
AWS_ACCESS_KEY_ID=your_aws_access_key_here
AWS_SECRET_ACCESS_KEY=your_aws_secret_key_here

# SageMaker Endpoints (comma-separated)
SAGEMAKER_ENDPOINTS=my-model-endpoint,another-endpoint
```

## 🎯 Usage Examples

### Basic Tool Usage
```python
from sagemaker_tool import SageMakerTool

# Create tool
tool = SageMakerTool(region_name="us-east-1")

# Use tool
result = tool._run(
    endpoint_name="my-model-endpoint",
    payload={"text": "Hello world"},
    content_type="application/json"
)
print(result)
```

### Agent Usage
```python
from agent import SageMakerAgent

# Create agent
agent = SageMakerAgent(
    sagemaker_endpoints=["my-model-endpoint"]
)

# Run query
response = agent.run("Analyze this text using my model")
print(response)
```

## 🧪 Testing

Run the test suite:
```bash
python3 -m pytest test_sagemaker_tool.py -v
```

## 🚀 Deployment

### Deploy Example Model
```bash
python3 deploy_example.py
```

This will:
1. Create a sample scikit-learn model
2. Package it for SageMaker
3. Deploy it to an endpoint
4. Test the endpoint

## 🔍 Troubleshooting

### Common Issues

1. **Authentication Errors**: Check AWS credentials
2. **Endpoint Not Found**: Verify endpoint names and regions
3. **Permission Denied**: Ensure IAM permissions for SageMaker
4. **Invalid Payload**: Check payload format matches model expectations

### Debug Mode
Set `verbose=True` in agent configuration for detailed logs.

## 📚 Next Steps

1. **Deploy Your Models**: Use `deploy_example.py` as a template
2. **Customize Tools**: Modify `sagemaker_tool.py` for specific needs
3. **Extend Agent**: Add more tools to `agent.py`
4. **Build Applications**: Use the agent in your applications

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

## 📄 License

MIT License - see LICENSE file for details.
