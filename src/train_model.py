"""
Model Training Module

This module trains multiple regression models for vehicle fuel efficiency prediction.
"""

import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor
from xgboost import XGBRegressor
import joblib
import warnings
warnings.filterwarnings('ignore')


class ModelTrainer:
    """
    A class to train and manage multiple ML models for regression.
    
    Models trained:
    1. Linear Regression
    2. Decision Tree Regressor
    3. Random Forest Regressor
    4. XGBoost Regressor
    """
    
    def __init__(self, X_train, y_train):
        """
        Initialize the ModelTrainer.
        
        Args:
            X_train (pd.DataFrame): Training features
            y_train (pd.Series): Training target values
        """
        self.X_train = X_train
        self.y_train = y_train
        self.models = {}
        self.trained_models = {}
        self.training_summary = {}
        
    def initialize_models(self):
        """
        Initialize all regression models with optimal hyperparameters.
        """
        print("\nInitializing models...")
        
        # 1. Linear Regression
        self.models['Linear Regression'] = LinearRegression()
        
        # 2. Decision Tree Regressor
        self.models['Decision Tree'] = DecisionTreeRegressor(
            max_depth=10,
            min_samples_split=5,
            min_samples_leaf=2,
            random_state=42
        )
        
        # 3. Random Forest Regressor
        self.models['Random Forest'] = RandomForestRegressor(
            n_estimators=100,
            max_depth=15,
            min_samples_split=5,
            min_samples_leaf=2,
            n_jobs=-1,
            random_state=42
        )
        
        # 4. XGBoost Regressor
        self.models['XGBoost'] = XGBRegressor(
            n_estimators=100,
            max_depth=6,
            learning_rate=0.1,
            subsample=0.8,
            colsample_bytree=0.8,
            random_state=42,
            verbosity=0
        )
        
        print(f"✓ {len(self.models)} models initialized")
        for name in self.models.keys():
            print(f"  - {name}")
    
    def train_model(self, model_name):
        """
        Train a specific model.
        
        Args:
            model_name (str): Name of the model to train
            
        Returns:
            model: Trained model
        """
        if model_name not in self.models:
            print(f"Model '{model_name}' not found")
            return None
        
        print(f"\nTraining {model_name}...")
        model = self.models[model_name]
        
        try:
            model.fit(self.X_train, self.y_train)
            self.trained_models[model_name] = model
            print(f"✓ {model_name} trained successfully")
            return model
        except Exception as e:
            print(f"✗ Error training {model_name}: {str(e)}")
            return None
    
    def train_all_models(self):
        """
        Train all initialized models.
        
        Returns:
            dict: Dictionary of trained models
        """
        print("\n" + "="*60)
        print("STARTING MODEL TRAINING")
        print("="*60)
        
        self.initialize_models()
        
        print("\n" + "-"*60)
        print("Training all models...")
        print("-"*60)
        
        for model_name in self.models.keys():
            self.train_model(model_name)
        
        print("\n" + "="*60)
        print(f"✓ ALL MODELS TRAINED SUCCESSFULLY ({len(self.trained_models)} models)")
        print("="*60)
        
        return self.trained_models
    
    def get_trained_model(self, model_name):
        """
        Get a trained model by name.
        
        Args:
            model_name (str): Name of the model
            
        Returns:
            model: Trained model or None if not found
        """
        return self.trained_models.get(model_name)
    
    def save_model(self, model_name, filepath):
        """
        Save a trained model to disk using joblib.
        
        Args:
            model_name (str): Name of the model to save
            filepath (str): Path where the model should be saved
            
        Returns:
            bool: True if saved successfully, False otherwise
        """
        if model_name not in self.trained_models:
            print(f"Model '{model_name}' not trained yet")
            return False
        
        try:
            model = self.trained_models[model_name]
            joblib.dump(model, filepath)
            print(f"✓ Model '{model_name}' saved to {filepath}")
            return True
        except Exception as e:
            print(f"✗ Error saving model: {str(e)}")
            return False
    
    def load_model(self, filepath):
        """
        Load a previously saved model from disk.
        
        Args:
            filepath (str): Path to the saved model
            
        Returns:
            model: Loaded model or None if failed
        """
        try:
            model = joblib.load(filepath)
            print(f"✓ Model loaded from {filepath}")
            return model
        except Exception as e:
            print(f"✗ Error loading model: {str(e)}")
            return None
    
    def get_model_summary(self):
        """
        Get summary of all trained models.
        
        Returns:
            pd.DataFrame: Summary information
        """
        summary_data = []
        
        for model_name, model in self.trained_models.items():
            summary_data.append({
                'Model': model_name,
                'Type': type(model).__name__,
                'Status': 'Trained'
            })
        
        return pd.DataFrame(summary_data)
    
    def get_model_parameters(self, model_name):
        """
        Get parameters of a trained model.
        
        Args:
            model_name (str): Name of the model
            
        Returns:
            dict: Model parameters
        """
        if model_name not in self.trained_models:
            print(f"Model '{model_name}' not found")
            return None
        
        model = self.trained_models[model_name]
        return model.get_params()


def train_models(X_train, y_train):
    """
    Convenience function to train all models in one call.
    
    Args:
        X_train (pd.DataFrame): Training features
        y_train (pd.Series): Training target values
        
    Returns:
        dict: Dictionary of trained models
    """
    trainer = ModelTrainer(X_train, y_train)
    return trainer.train_all_models()


if __name__ == "__main__":
    # Example usage
    print("Model Training Module - Example Usage")
    
    # Create sample data
    np.random.seed(42)
    X_train = pd.DataFrame({
        'cylinders': np.random.randint(3, 9, 50),
        'displacement': np.random.rand(50) * 400,
        'horsepower': np.random.rand(50) * 200,
        'weight': np.random.rand(50) * 5000,
        'acceleration': np.random.rand(50) * 25,
        'model_year': np.random.randint(70, 83, 50)
    })
    
    y_train = 10 + 0.5 * X_train['weight']/1000 - 0.2 * X_train['cylinders'] + np.random.rand(50) * 5
    
    trainer = ModelTrainer(X_train, y_train)
    models = trainer.train_all_models()
    
    print("\nModel Summary:")
    print(trainer.get_model_summary())
