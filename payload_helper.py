#!/usr/bin/env python3
"""
Payload Helper for SageMaker Endpoint as Tool.
This helps convert different input formats to the correct payload format.
"""

def create_payload(data, data_type="features"):
    """
    Create a properly formatted payload for SageMaker endpoints.
    
    Args:
        data: The input data (list, dict, or string)
        data_type: The type of data ("features", "text", "image", etc.)
    
    Returns:
        dict: Properly formatted payload
    """
    
    if isinstance(data, list):
        # Convert list to dictionary format
        if data_type == "features":
            return {"features": data}
        elif data_type == "text":
            return {"text": " ".join(map(str, data))}
        elif data_type == "data":
            return {"data": data}
        else:
            return {data_type: data}
    
    elif isinstance(data, str):
        # Convert string to appropriate format
        if data_type == "text":
            return {"text": data}
        elif data_type == "prompt":
            return {"prompt": data}
        else:
            return {data_type: data}
    
    elif isinstance(data, dict):
        # Already a dictionary, return as-is
        return data
    
    else:
        # Convert other types to string
        return {data_type: str(data)}

def show_correct_examples():
    """Show correct payload examples."""
    print("🔧 **CORRECT PAYLOAD FORMATS:**")
    print("=" * 50)
    
    print("\n❌ **WRONG (causes error):**")
    print("Data: [1.0, 2.0, 3.0, 4.0]")
    print("Error: Input should be a valid dictionary")
    
    print("\n✅ **CORRECT FORMATS:**")
    
    print("\n1. **For numerical features:**")
    print("Data: [1.0, 2.0, 3.0, 4.0]")
    print("Correct payload: {'features': [1.0, 2.0, 3.0, 4.0]}")
    
    print("\n2. **For text data:**")
    print("Data: 'I love this product!'")
    print("Correct payload: {'text': 'I love this product!'}")
    
    print("\n3. **For structured data:**")
    print("Data: {'age': 25, 'income': 50000}")
    print("Correct payload: {'data': {'age': 25, 'income': 50000}}")
    
    print("\n4. **For batch processing:**")
    print("Data: [[1.0, 2.0], [3.0, 4.0]]")
    print("Correct payload: {'instances': [[1.0, 2.0], [3.0, 4.0]]}")

def show_usage_examples():
    """Show how to use the helper function."""
    print("\n" + "=" * 50)
    print("💡 **USAGE EXAMPLES:**")
    
    print("\n**Using the helper function:**")
    print("```python")
    print("from payload_helper import create_payload")
    print("")
    print("# Convert list to features payload")
    print("payload = create_payload([1.0, 2.0, 3.0, 4.0], 'features')")
    print("print(payload)  # {'features': [1.0, 2.0, 3.0, 4.0]}")
    print("")
    print("# Convert string to text payload")
    print("payload = create_payload('I love this product!', 'text')")
    print("print(payload)  # {'text': 'I love this product!'}")
    print("```")
    
    print("\n**Using with SageMaker tool:**")
    print("```python")
    print("from sagemaker_tool import SageMakerTool")
    print("from payload_helper import create_payload")
    print("")
    print("tool = SageMakerTool(region_name='us-east-1')")
    print("payload = create_payload([1.0, 2.0, 3.0, 4.0], 'features')")
    print("result = tool._run(")
    print("    endpoint_name='my-model',")
    print("    payload=payload,")
    print("    content_type='application/json'")
    print(")")
    print("```")

def show_common_fixes():
    """Show common fixes for the validation error."""
    print("\n" + "=" * 50)
    print("🔧 **COMMON FIXES FOR VALIDATION ERROR:**")
    
    print("\n**Problem:** Passing list directly as payload")
    print("❌ Wrong: payload=[1.0, 2.0, 3.0, 4.0]")
    
    print("\n**Solutions:**")
    print("✅ Fix 1: Wrap in dictionary")
    print("   payload={'features': [1.0, 2.0, 3.0, 4.0]}")
    
    print("✅ Fix 2: Use data key")
    print("   payload={'data': [1.0, 2.0, 3.0, 4.0]}")
    
    print("✅ Fix 3: Use instances key")
    print("   payload={'instances': [1.0, 2.0, 3.0, 4.0]}")
    
    print("✅ Fix 4: Use helper function")
    print("   payload = create_payload([1.0, 2.0, 3.0, 4.0], 'features')")

if __name__ == "__main__":
    show_correct_examples()
    show_usage_examples()
    show_common_fixes()
    
    print("\n" + "=" * 50)
    print("🎯 **QUICK FIX FOR YOUR ERROR:**")
    print("Instead of: [1.0, 2.0, 3.0, 4.0]")
    print("Use: {'features': [1.0, 2.0, 3.0, 4.0]}")
    print("\n💡 **Or use the helper function to convert automatically!**")
