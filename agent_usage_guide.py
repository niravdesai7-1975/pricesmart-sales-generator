#!/usr/bin/env python3
"""
Complete guide on how to use the SageMaker Agent.
This shows all the different ways to run and interact with the agent.
"""

def show_agent_usage():
    """Show how to use the SageMaker agent."""
    print("🤖 **SAGEMAKER AGENT USAGE GUIDE**")
    print("=" * 60)
    
    print("\n🚀 **METHOD 1: Interactive CLI (Easiest)**")
    print("```bash")
    print("python3 main.py")
    print("```")
    print("Then type questions when you see 'You:' prompt")
    print("Example conversation:")
    print("You: Hello, what can you help me with?")
    print("Agent: I can help you with SageMaker endpoints...")
    print("You: quit")
    print("```")
    
    print("\n💻 **METHOD 2: Programmatic Usage**")
    print("```python")
    print("from agent import SageMakerAgent")
    print("from dotenv import load_dotenv")
    print("import os")
    print("")
    print("# Load environment variables")
    print("load_dotenv()")
    print("")
    print("# Create agent with SageMaker endpoints")
    print("agent = SageMakerAgent(")
    print("    model_name='gpt-3.5-turbo',")
    print("    sagemaker_endpoints=['my-model-endpoint-1', 'my-model-endpoint-2']")
    print(")")
    print("")
    print("# Ask questions")
    print("response = agent.run('Hello, what can you help me with?')")
    print("print(response)")
    print("```")
    
    print("\n🧪 **METHOD 3: Test Script**")
    print("```bash")
    print("python3 test_agent.py")
    print("```")
    print("This runs a predefined test without interaction")

def show_example_questions():
    """Show example questions you can ask the agent."""
    print("\n" + "=" * 60)
    print("💬 **EXAMPLE QUESTIONS TO ASK THE AGENT:**")
    
    print("\n**General Questions:**")
    questions = [
        "Hello, what can you help me with?",
        "What SageMaker endpoints do you have available?",
        "How do I use the SageMaker tools?",
        "What can you analyze for me?"
    ]
    for i, q in enumerate(questions, 1):
        print(f"{i}. {q}")
    
    print("\n**Data Analysis Questions:**")
    data_questions = [
        "Analyze this text: 'I love this product!'",
        "Classify this data: [1.0, 2.0, 3.0, 4.0]",
        "What's the sentiment of this review: 'This is terrible!'",
        "Process this information using my model"
    ]
    for i, q in enumerate(data_questions, 1):
        print(f"{i}. {q}")
    
    print("\n**Machine Learning Questions:**")
    ml_questions = [
        "Use the SageMaker endpoint to predict the outcome",
        "Run inference on this dataset",
        "What does my model think about this input?",
        "Make a prediction using my deployed model"
    ]
    for i, q in enumerate(ml_questions, 1):
        print(f"{i}. {q}")

def show_step_by_step():
    """Show step-by-step instructions."""
    print("\n" + "=" * 60)
    print("📋 **STEP-BY-STEP INSTRUCTIONS:**")
    
    print("\n**Step 1: Make sure you're in the right directory**")
    print("```bash")
    print("pwd")
    print("# Should show: /Users/niravdesai/sagemaker-endpoint-tool")
    print("```")
    
    print("\n**Step 2: Check your credentials are set**")
    print("```bash")
    print("python3 verify_credentials.py")
    print("```")
    
    print("\n**Step 3: Run the agent**")
    print("```bash")
    print("python3 main.py")
    print("```")
    
    print("\n**Step 4: Start asking questions**")
    print("When you see 'You:', type your question and press Enter")
    print("Example:")
    print("You: Hello, what can you help me with?")
    print("Agent: [Response will appear here]")
    
    print("\n**Step 5: Exit when done**")
    print("Type 'quit' to exit the application")

def show_troubleshooting():
    """Show common issues and solutions."""
    print("\n" + "=" * 60)
    print("🔧 **TROUBLESHOOTING:**")
    
    print("\n**Issue 1: Agent not responding**")
    print("❌ Problem: Agent seems stuck or not responding")
    print("✅ Solution: Check your OpenAI API key and billing")
    print("   Run: python3 verify_credentials.py")
    
    print("\n**Issue 2: SageMaker endpoint errors**")
    print("❌ Problem: 'Endpoint not found' or similar errors")
    print("✅ Solution: Check your endpoint names and AWS credentials")
    print("   Update SAGEMAKER_ENDPOINTS in your .env file")
    
    print("\n**Issue 3: Validation errors**")
    print("❌ Problem: Payload validation errors")
    print("✅ Solution: Use proper payload format")
    print("   Example: 'Classify this data: [1.0, 2.0, 3.0, 4.0]'")
    
    print("\n**Issue 4: Import errors**")
    print("❌ Problem: Module not found errors")
    print("✅ Solution: Install dependencies")
    print("   Run: pip install -r requirements.txt")

def show_advanced_usage():
    """Show advanced usage patterns."""
    print("\n" + "=" * 60)
    print("⚡ **ADVANCED USAGE:**")
    
    print("\n**Custom Agent Configuration:**")
    print("```python")
    print("from agent import SageMakerAgent")
    print("")
    print("# Custom configuration")
    print("agent = SageMakerAgent(")
    print("    model_name='gpt-4',  # Use GPT-4 instead of GPT-3.5")
    print("    temperature=0.1,     # Lower temperature for more consistent responses")
    print("    region_name='us-west-2',  # Different AWS region")
    print("    sagemaker_endpoints=['endpoint1', 'endpoint2', 'endpoint3']")
    print(")")
    print("```")
    
    print("\n**Adding Endpoints Dynamically:**")
    print("```python")
    print("agent = SageMakerAgent(sagemaker_endpoints=['endpoint1'])")
    print("agent.add_endpoint('endpoint2')  # Add new endpoint")
    print("agent.add_endpoint('endpoint3')  # Add another endpoint")
    print("```")
    
    print("\n**Batch Processing:**")
    print("```python")
    print("questions = [")
    print("    'Analyze this text: \"I love this product!\"',")
    print("    'Classify this data: [1.0, 2.0, 3.0, 4.0]',")
    print("    'What is the sentiment of: \"This is terrible!\"'")
    print("]")
    print("")
    print("for question in questions:")
    print("    response = agent.run(question)")
    print("    print(f'Q: {question}')")
    print("    print(f'A: {response}')")
    print("    print('-' * 50)")
    print("```")

if __name__ == "__main__":
    show_agent_usage()
    show_example_questions()
    show_step_by_step()
    show_troubleshooting()
    show_advanced_usage()
    
    print("\n" + "=" * 60)
    print("🎯 **QUICK START:**")
    print("1. Run: python3 main.py")
    print("2. Type: Hello, what can you help me with?")
    print("3. Press Enter")
    print("4. Enjoy your AI agent!")
    print("\n💡 **Need help? The agent can answer questions about itself!**")
