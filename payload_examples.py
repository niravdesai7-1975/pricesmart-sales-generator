#!/usr/bin/env python3
"""
Payload Examples for SageMaker Endpoint as Tool.
This script shows how to format input data for different types of models.
"""

def show_payload_examples():
    """Show examples of different payload formats for SageMaker models."""
    print("📊 SageMaker Payload Examples")
    print("=" * 50)
    
    print("\n🔤 **TEXT CLASSIFICATION MODELS:**")
    print("Example 1: Simple text classification")
    text_payload_1 = {
        "text": "I love this product! It's amazing and works perfectly.",
        "max_length": 128
    }
    print(f"Payload: {text_payload_1}")
    
    print("\nExample 2: Multiple texts for batch processing")
    text_payload_2 = {
        "texts": [
            "This is a great product!",
            "I hate this, it's terrible.",
            "It's okay, nothing special."
        ],
        "return_probabilities": True
    }
    print(f"Payload: {text_payload_2}")
    
    print("\n📈 **NUMERICAL/REGRESSION MODELS:**")
    print("Example 1: Simple feature array")
    numerical_payload_1 = {
        "features": [1.5, 2.3, 0.8, 4.1, 2.9]
    }
    print(f"Payload: {numerical_payload_1}")
    
    print("\nExample 2: Structured data")
    numerical_payload_2 = {
        "data": {
            "age": 25,
            "income": 50000,
            "education_years": 16,
            "experience_years": 3
        }
    }
    print(f"Payload: {numerical_payload_2}")
    
    print("\n🖼️ **IMAGE PROCESSING MODELS:**")
    print("Example 1: Base64 encoded image")
    image_payload_1 = {
        "image": "data:image/jpeg;base64,/9j/4AAQSkZJRgABAQAAAQ...",
        "image_format": "jpeg",
        "resize": [224, 224]
    }
    print(f"Payload: {image_payload_1}")
    
    print("\nExample 2: Image URL")
    image_payload_2 = {
        "image_url": "https://example.com/image.jpg",
        "image_format": "jpeg"
    }
    print(f"Payload: {image_payload_2}")
    
    print("\n📊 **TABULAR DATA MODELS:**")
    print("Example 1: CSV-like data")
    tabular_payload_1 = {
        "data": [
            [1.0, 2.0, 3.0, 4.0],
            [5.0, 6.0, 7.0, 8.0],
            [9.0, 10.0, 11.0, 12.0]
        ],
        "columns": ["feature1", "feature2", "feature3", "feature4"]
    }
    print(f"Payload: {tabular_payload_1}")
    
    print("\nExample 2: Dictionary format")
    tabular_payload_2 = {
        "instances": [
            {"feature1": 1.0, "feature2": 2.0, "feature3": 3.0},
            {"feature1": 4.0, "feature2": 5.0, "feature3": 6.0}
        ]
    }
    print(f"Payload: {tabular_payload_2}")
    
    print("\n🤖 **LANGUAGE MODELS:**")
    print("Example 1: Text generation")
    language_payload_1 = {
        "prompt": "Write a short story about a robot",
        "max_tokens": 100,
        "temperature": 0.7
    }
    print(f"Payload: {language_payload_1}")
    
    print("\nExample 2: Question answering")
    language_payload_2 = {
        "context": "The quick brown fox jumps over the lazy dog.",
        "question": "What animal jumps over the dog?",
        "max_answer_length": 50
    }
    print(f"Payload: {language_payload_2}")
    
    print("\n🔍 **RECOMMENDATION MODELS:**")
    print("Example 1: User-item recommendation")
    rec_payload_1 = {
        "user_id": "user123",
        "item_ids": ["item1", "item2", "item3"],
        "num_recommendations": 5
    }
    print(f"Payload: {rec_payload_1}")
    
    print("\nExample 2: Collaborative filtering")
    rec_payload_2 = {
        "user_features": [1.0, 0.5, 0.8],
        "item_features": [0.2, 0.9, 0.3],
        "interaction_type": "rating"
    }
    print(f"Payload: {rec_payload_2}")

def show_common_formats():
    """Show common payload formats used by different frameworks."""
    print("\n" + "=" * 50)
    print("🛠️ **COMMON FRAMEWORK FORMATS:**")
    
    print("\n📦 **Scikit-learn Models:**")
    sklearn_payload = {
        "data": [[1.0, 2.0, 3.0], [4.0, 5.0, 6.0]]
    }
    print(f"Payload: {sklearn_payload}")
    
    print("\n🧠 **TensorFlow/PyTorch Models:**")
    tf_payload = {
        "instances": [
            {"input": [1.0, 2.0, 3.0]},
            {"input": [4.0, 5.0, 6.0]}
        ]
    }
    print(f"Payload: {tf_payload}")
    
    print("\n📊 **XGBoost Models:**")
    xgb_payload = {
        "data": [1.0, 2.0, 3.0, 4.0],
        "feature_names": ["f1", "f2", "f3", "f4"]
    }
    print(f"Payload: {xgb_payload}")
    
    print("\n🤗 **Hugging Face Models:**")
    hf_payload = {
        "inputs": "I love this product!",
        "parameters": {
            "max_length": 50,
            "temperature": 0.7
        }
    }
    print(f"Payload: {hf_payload}")

def show_usage_examples():
    """Show how to use these payloads with the SageMaker tool."""
    print("\n" + "=" * 50)
    print("💡 **HOW TO USE WITH SAGEMAKER TOOL:**")
    
    print("\n1. **Direct Tool Usage:**")
    print("```python")
    print("from sagemaker_tool import SageMakerTool")
    print("")
    print("tool = SageMakerTool(region_name='us-east-1')")
    print("result = tool._run(")
    print("    endpoint_name='my-text-classifier',")
    print("    payload={'text': 'I love this product!'},")
    print("    content_type='application/json'")
    print(")")
    print("```")
    
    print("\n2. **Agent Usage:**")
    print("```python")
    print("from agent import SageMakerAgent")
    print("")
    print("agent = SageMakerAgent(sagemaker_endpoints=['my-model'])")
    print("response = agent.run(")
    print("    'Analyze this text: \"I love this product!\"'")
    print(")")
    print("```")
    
    print("\n3. **Interactive CLI:**")
    print("```bash")
    print("python3 main.py")
    print("You: Analyze this text: 'I love this product!'")
    print("```")

def show_troubleshooting():
    """Show common issues and solutions."""
    print("\n" + "=" * 50)
    print("🔧 **TROUBLESHOOTING:**")
    
    print("\n❌ **Common Issues:**")
    print("1. Wrong payload format for your model")
    print("2. Missing required fields")
    print("3. Incorrect data types")
    print("4. Model expects different input shape")
    
    print("\n✅ **Solutions:**")
    print("1. Check your model's documentation")
    print("2. Test with sample data first")
    print("3. Use the model's training data format")
    print("4. Verify data types and shapes")
    
    print("\n🧪 **Testing Tips:**")
    print("1. Start with simple, known data")
    print("2. Use the demo mode to test")
    print("3. Check model logs for errors")
    print("4. Validate payload format before sending")

if __name__ == "__main__":
    show_payload_examples()
    show_common_formats()
    show_usage_examples()
    show_troubleshooting()
    
    print("\n" + "=" * 50)
    print("🎯 **NEXT STEPS:**")
    print("1. Identify your model type")
    print("2. Choose the appropriate payload format")
    print("3. Test with sample data")
    print("4. Use the SageMaker tool to send requests")
    print("\n💡 **Need help? Run: python3 main.py and ask questions!**")
