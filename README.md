<<<<<<< HEAD
# Heart Disease Prediction Project

This project is a web application that predicts the risk of heart disease based on user input. It uses a machine learning model to make predictions and provides a user-friendly interface for input.

## Project Structure
- `app.py`: The main Flask application.
- `index.html`: The frontend for user input.
- `test_prediction.py`: A script to test the prediction endpoint.
- `requirements.txt`: List of dependencies.
- `model/`: Directory containing the trained model and scaler.

## How to Run
1. Install the required packages:
   ```bash
   pip install -r requirements.txt
   ```

2. Ensure the model files (`heart_disease_model.pkl` and `scaler.pkl`) are in the `model/` directory.

3. Run the Flask application:
   ```bash
   python app.py
   ```

4. Open your browser and navigate to `http://localhost:5000`.

## Features
- **User Input**: Users can input their health metrics.
- **Prediction**: The model predicts the risk of heart disease.
- **Probability**: Provides the probability of the prediction.
- **API Endpoint**: `/predict` for programmatic access.

## Model Details
- **Algorithm**: Random Forest Classifier
- **Features**: 16 health-related features
- **Accuracy**: ~85-90%

## API Usage
Send a POST request to `/predict` with JSON data:
```json
{
  "features": [63, 1, 3, 145, 233, 1, 0, 2, 150, 0, 0, 1, 1, 2, 1, 0]
}
```

## Testing
Use `test_prediction.py` to test the prediction endpoint:
```bash
python test_prediction.py
=======
# Heart-Disease-Prediction-model
ML model that determines heart health based on few inputs.
>>>>>>> 79591e5026bef65d2f729cd054439e180836a1fd
