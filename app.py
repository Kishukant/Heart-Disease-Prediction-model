from flask import Flask, request, jsonify
import joblib
import numpy as np
from flask_cors import CORS

app = Flask(__name__, static_folder='.', static_url_path='')
CORS(app)

# Load the saved model and scaler
model = joblib.load('heart_disease_model.pkl')
scaler = joblib.load('scaler.pkl')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.get_json(force=True)
        raw_features = data['features']
        
        # Ensure we have exactly 16 features as expected by the model
        if len(raw_features) != 16:
            return jsonify({'error': f'Expected 16 features, got {len(raw_features)}'}), 400
        
        # Convert to numpy array and reshape
        features = np.array(raw_features).reshape(1, -1)
        
        # Apply scaling
        features_scaled = scaler.transform(features)
        
        # Make prediction
        prediction = model.predict(features_scaled)[0]
        probability = model.predict_proba(features_scaled)[0][1]
        
        return jsonify({
            'prediction': int(prediction), 
            'probability': float(probability),
            'risk_level': 'High' if prediction == 1 else 'Low'
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/')
def home():
    return app.send_static_file('index.html')

if __name__ == '__main__':
    app.run(debug=True)
