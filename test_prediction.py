import requests
import json

def test_prediction():
    """Test the heart disease prediction endpoint."""
    
    # Define the URL for the prediction endpoint
    url = 'http://127.0.0.1:5000/predict'
    
    # Sample input data with 16 features
    test_cases = [
        {
            "name": "High Risk Patient",
            "features": [63, 1, 3, 145, 233, 1, 0, 2, 150, 0, 0, 1, 1, 2, 1, 0]
        },
        {
            "name": "Low Risk Patient", 
            "features": [41, 0, 1, 130, 204, 0, 0, 2, 172, 0, 0, 0, 0, 1, 0, 0]
        }
    ]
    
    for test_case in test_cases:
        print(f"\nTesting: {test_case['name']}")
        print(f"Features: {test_case['features']}")
        
        try:
            response = requests.post(url, json=test_case)
            result = response.json()
            
            print(f"Status Code: {response.status_code}")
            print(f"Response: {json.dumps(result, indent=2)}")
            
        except Exception as e:
            print(f"Error: {str(e)}")

if __name__ == "__main__":
    test_prediction()
