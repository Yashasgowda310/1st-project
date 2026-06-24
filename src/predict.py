"""
Prediction Module

This module handles making predictions on new vehicle data using the trained model.
"""

import pandas as pd
import numpy as np
import joblib
import warnings
warnings.filterwarnings('ignore')


class VehiclePredictor:
    """
    A class to make predictions for vehicle fuel efficiency using a trained model.
    """
    
    def __init__(self, model_path, scaler_path=None):
        """
        Initialize the VehiclePredictor with a trained model.
        
        Args:
            model_path (str): Path to the saved model (.pkl file)
            scaler_path (str): Path to the saved scaler (optional)
        """
        self.model = self.load_model(model_path)
        self.scaler = None
        if scaler_path:
            self.scaler = joblib.load(scaler_path)
        
    def load_model(self, model_path):
        """
        Load a trained model from disk.
        
        Args:
            model_path (str): Path to the saved model
            
        Returns:
            model: Loaded model
        """
        try:
            model = joblib.load(model_path)
            print(f"✓ Model loaded from {model_path}")
            return model
        except Exception as e:
            print(f"✗ Error loading model: {str(e)}")
            return None
    
    def predict_single(self, features_dict):
        """
        Make a prediction for a single vehicle.
        
        Args:
            features_dict (dict): Dictionary of vehicle features
                                 Keys should match training features
                                 
        Returns:
            float: Predicted MPG
        """
        try:
            # Create DataFrame from dictionary
            features_df = pd.DataFrame([features_dict])
            
            # Scale features if scaler is available
            if self.scaler:
                features_scaled = self.scaler.transform(features_df)
                features_scaled = pd.DataFrame(features_scaled, columns=features_df.columns)
                prediction = self.model.predict(features_scaled)[0]
            else:
                prediction = self.model.predict(features_df)[0]
            
            return round(prediction, 2)
        except Exception as e:
            print(f"Error making prediction: {str(e)}")
            return None
    
    def predict_batch(self, features_df):
        """
        Make predictions for multiple vehicles.
        
        Args:
            features_df (pd.DataFrame): DataFrame of vehicle features
            
        Returns:
            np.array: Predicted MPG values
        """
        try:
            # Scale features if scaler is available
            if self.scaler:
                features_scaled = self.scaler.transform(features_df)
                features_scaled = pd.DataFrame(features_scaled, columns=features_df.columns)
                predictions = self.model.predict(features_scaled)
            else:
                predictions = self.model.predict(features_df)
            
            return np.round(predictions, 2)
        except Exception as e:
            print(f"Error making batch predictions: {str(e)}")
            return None
    
    def predict_with_confidence(self, features_dict):
        """
        Make a prediction with confidence information.
        (Confidence based on prediction value ranges)
        
        Args:
            features_dict (dict): Dictionary of vehicle features
            
        Returns:
            dict: Prediction with additional information
        """
        prediction = self.predict_single(features_dict)
        
        if prediction is None:
            return None
        
        # Determine confidence level based on predicted MPG
        if prediction < 10:
            confidence = "Low MPG - High fuel consumption"
            efficiency = "Poor"
        elif prediction < 20:
            confidence = "Below average fuel efficiency"
            efficiency = "Fair"
        elif prediction < 30:
            confidence = "Good fuel efficiency"
            efficiency = "Good"
        else:
            confidence = "Excellent fuel efficiency"
            efficiency = "Excellent"
        
        return {
            'predicted_mpg': prediction,
            'efficiency_level': efficiency,
            'interpretation': confidence
        }
    
    def validate_input(self, features_dict, required_features):
        """
        Validate that all required features are present in the input.
        
        Args:
            features_dict (dict): Dictionary of vehicle features
            required_features (list): List of required feature names
            
        Returns:
            tuple: (is_valid, missing_features)
        """
        missing = [f for f in required_features if f not in features_dict]
        return len(missing) == 0, missing


class PredictionRequest:
    """
    A class to structure and validate prediction requests.
    """
    
    def __init__(self):
        """Initialize with required features for vehicle prediction."""
        self.required_features = [
            'cylinders',
            'displacement',
            'horsepower',
            'weight',
            'acceleration',
            'model_year',
            'origin_Europe',
            'origin_Japan'
        ]
    
    def create_request(self, cylinders, displacement, horsepower, weight, 
                      acceleration, model_year, origin):
        """
        Create a prediction request for a vehicle.
        
        Args:
            cylinders (int): Number of cylinders
            displacement (float): Engine displacement
            horsepower (float): Engine horsepower
            weight (float): Vehicle weight
            acceleration (float): Acceleration (0-60 mph)
            model_year (int): Model year
            origin (str): Vehicle origin ('USA', 'Europe', or 'Japan')
            
        Returns:
            dict: Formatted prediction request
        """
        # Create origin features
        origin_europe = 1 if origin == 'Europe' else 0
        origin_japan = 1 if origin == 'Japan' else 0
        
        request = {
            'cylinders': cylinders,
            'displacement': displacement,
            'horsepower': horsepower,
            'weight': weight,
            'acceleration': acceleration,
            'model_year': model_year,
            'origin_Europe': origin_europe,
            'origin_Japan': origin_japan
        }
        
        return request
    
    def validate_request(self, request):
        """
        Validate a prediction request.
        
        Args:
            request (dict): Prediction request
            
        Returns:
            tuple: (is_valid, errors)
        """
        errors = []
        
        # Check required fields
        for feature in self.required_features:
            if feature not in request:
                errors.append(f"Missing feature: {feature}")
        
        # Validate value ranges
        if 'cylinders' in request:
            if not (2 <= request['cylinders'] <= 12):
                errors.append("Cylinders should be between 2 and 12")
        
        if 'weight' in request:
            if not (500 <= request['weight'] <= 10000):
                errors.append("Weight should be between 500 and 10000 lbs")
        
        if 'horsepower' in request:
            if not (40 <= request['horsepower'] <= 250):
                errors.append("Horsepower should be between 40 and 250")
        
        if 'model_year' in request:
            if not (70 <= request['model_year'] <= 82):
                errors.append("Model year should be between 70 and 82")
        
        return len(errors) == 0, errors


def make_prediction(model_path, vehicle_features):
    """
    Convenience function to make a single prediction.
    
    Args:
        model_path (str): Path to the saved model
        vehicle_features (dict): Dictionary of vehicle features
        
    Returns:
        float: Predicted MPG
    """
    predictor = VehiclePredictor(model_path)
    return predictor.predict_single(vehicle_features)


if __name__ == "__main__":
    # Example usage
    print("Prediction Module - Example Usage\n")
    
    # Example vehicle data
    vehicle = {
        'cylinders': 8,
        'displacement': 307.0,
        'horsepower': 130.0,
        'weight': 3504.0,
        'acceleration': 12.0,
        'model_year': 70,
        'origin_Europe': 0,
        'origin_Japan': 0
    }
    
    print("Sample Vehicle Features:")
    for key, value in vehicle.items():
        print(f"  {key}: {value}")
    
    # Validate request
    request_creator = PredictionRequest()
    is_valid, errors = request_creator.validate_request(vehicle)
    
    print(f"\nRequest Validation: {'✓ Valid' if is_valid else '✗ Invalid'}")
    if errors:
        for error in errors:
            print(f"  - {error}")
    
    print("\n" + "="*60)
    print("To make actual predictions, provide path to trained model")
    print("="*60)
