"""
Example deployment script for SageMaker endpoints.
This script shows how to deploy a simple model to SageMaker for use with the tool.
"""

import boto3
import sagemaker
from sagemaker.sklearn import SKLearn
from sagemaker.sklearn.model import SKLearnModel
import joblib
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split


def create_sample_model():
    """Create a sample sklearn model for deployment."""
    # Generate sample data
    X, y = make_classification(n_samples=1000, n_features=4, n_classes=2, random_state=42)
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    # Train a simple model
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)
    
    # Save the model
    model_path = "model.joblib"
    joblib.dump(model, model_path)
    
    print(f"Model saved to {model_path}")
    print(f"Model accuracy: {model.score(X_test, y_test):.3f}")
    
    return model_path


def create_inference_script():
    """Create the inference script for SageMaker."""
    inference_code = '''
import joblib
import json
import numpy as np


def model_fn(model_dir):
    """Load the model from the model directory."""
    model = joblib.load(f"{model_dir}/model.joblib")
    return model


def input_fn(request_body, request_content_type):
    """Parse input data."""
    if request_content_type == 'application/json':
        data = json.loads(request_body)
        # Convert to numpy array
        if isinstance(data, list):
            return np.array(data)
        elif isinstance(data, dict) and 'data' in data:
            return np.array(data['data'])
        else:
            raise ValueError("Invalid input format")
    else:
        raise ValueError(f"Unsupported content type: {request_content_type}")


def predict_fn(input_data, model):
    """Make predictions."""
    predictions = model.predict(input_data)
    probabilities = model.predict_proba(input_data)
    
    return {
        'predictions': predictions.tolist(),
        'probabilities': probabilities.tolist()
    }


def output_fn(prediction, content_type):
    """Format the output."""
    if content_type == 'application/json':
        return json.dumps(prediction)
    else:
        raise ValueError(f"Unsupported content type: {content_type}")
'''
    
    with open("inference.py", "w") as f:
        f.write(inference_code)
    
    print("Inference script created: inference.py")


def deploy_model(sagemaker_session, role, model_path, endpoint_name="sagemaker-tool-example"):
    """Deploy the model to SageMaker."""
    # Create the model
    sklearn_model = SKLearnModel(
        model_data=f"s3://{sagemaker_session.default_bucket()}/models/model.tar.gz",
        role=role,
        entry_point="inference.py",
        framework_version="1.0-1",
        py_version="py3"
    )
    
    # Deploy the model
    predictor = sklearn_model.deploy(
        initial_instance_count=1,
        instance_type="ml.t2.medium",
        endpoint_name=endpoint_name
    )
    
    print(f"Model deployed to endpoint: {endpoint_name}")
    return predictor


def test_endpoint(predictor, endpoint_name):
    """Test the deployed endpoint."""
    # Sample test data
    test_data = [[1.0, 2.0, 3.0, 4.0], [5.0, 6.0, 7.0, 8.0]]
    
    try:
        # Test the endpoint
        response = predictor.predict(test_data)
        print(f"Test prediction successful: {response}")
        
        # Test with JSON format
        import json
        json_data = {"data": test_data}
        response_json = predictor.predict(json.dumps(json_data))
        print(f"JSON test prediction successful: {response_json}")
        
    except Exception as e:
        print(f"Error testing endpoint: {str(e)}")


def main():
    """Main deployment function."""
    print("SageMaker Model Deployment Example")
    print("=" * 40)
    
    # Initialize SageMaker session
    sagemaker_session = sagemaker.Session()
    role = sagemaker.get_execution_role()
    
    print(f"Using SageMaker session: {sagemaker_session}")
    print(f"Using IAM role: {role}")
    
    # Create sample model
    print("\n1. Creating sample model...")
    model_path = create_sample_model()
    
    # Create inference script
    print("\n2. Creating inference script...")
    create_inference_script()
    
    # Package model
    print("\n3. Packaging model...")
    import tarfile
    with tarfile.open("model.tar.gz", "w:gz") as tar:
        tar.add("model.joblib")
        tar.add("inference.py")
    
    # Upload to S3
    print("\n4. Uploading model to S3...")
    sagemaker_session.upload_data(
        path="model.tar.gz",
        bucket=sagemaker_session.default_bucket(),
        key_prefix="models"
    )
    
    # Deploy model
    print("\n5. Deploying model...")
    endpoint_name = "sagemaker-tool-example"
    predictor = deploy_model(sagemaker_session, role, model_path, endpoint_name)
    
    # Test endpoint
    print("\n6. Testing endpoint...")
    test_endpoint(predictor, endpoint_name)
    
    print(f"\nDeployment complete! Endpoint name: {endpoint_name}")
    print("You can now use this endpoint with the SageMaker tool.")


if __name__ == "__main__":
    main()
