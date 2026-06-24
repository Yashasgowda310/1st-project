"""
Feature Engineering Module

This module creates new features from existing ones to improve model performance.
"""

import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler
import warnings
warnings.filterwarnings('ignore')


class FeatureEngineer:
    """
    A class to perform feature engineering tasks:
    - Power to Weight ratio
    - Engine Size Index
    - Vehicle Age
    - Feature importance analysis
    """
    
    def __init__(self, X_train, X_test, y_train=None):
        """
        Initialize the FeatureEngineer.
        
        Args:
            X_train (pd.DataFrame): Training features
            X_test (pd.DataFrame): Testing features
            y_train (pd.Series): Training target (optional)
        """
        self.X_train = X_train.copy()
        self.X_test = X_test.copy()
        self.y_train = y_train
        self.feature_importance_scores = None
        self.original_features = list(X_train.columns)
        
    def create_power_to_weight_ratio(self):
        """
        Create Power to Weight ratio feature.
        Formula: horsepower / weight
        
        This ratio indicates the power efficiency of the vehicle.
        """
        print("Creating Power_to_Weight feature...")
        
        if 'horsepower' in self.X_train.columns and 'weight' in self.X_train.columns:
            # Avoid division by zero
            self.X_train['power_to_weight'] = self.X_train['horsepower'] / (self.X_train['weight'] + 1e-6)
            self.X_test['power_to_weight'] = self.X_test['horsepower'] / (self.X_test['weight'] + 1e-6)
            print("✓ Power_to_Weight ratio created")
        else:
            print("✗ Required columns not found")
    
    def create_engine_size_index(self):
        """
        Create Engine Size Index feature.
        Formula: displacement * cylinders
        
        This represents the total engine capacity.
        """
        print("Creating Engine_Size_Index feature...")
        
        if 'displacement' in self.X_train.columns and 'cylinders' in self.X_train.columns:
            self.X_train['engine_size_index'] = self.X_train['displacement'] * self.X_train['cylinders']
            self.X_test['engine_size_index'] = self.X_test['displacement'] * self.X_test['cylinders']
            print("✓ Engine_Size_Index created")
        else:
            print("✗ Required columns not found")
    
    def create_vehicle_age(self, current_year=2024):
        """
        Create Vehicle Age feature.
        Formula: current_year - model_year
        
        Args:
            current_year (int): Current year for age calculation (default: 2024)
        """
        print(f"Creating Vehicle_Age feature (current year: {current_year})...")
        
        if 'model_year' in self.X_train.columns:
            # Model year is in short format (70, 71, etc.)
            # Convert to full year: 70 -> 1970, 80 -> 1980, etc.
            self.X_train['vehicle_age'] = current_year - (1900 + self.X_train['model_year'])
            self.X_test['vehicle_age'] = current_year - (1900 + self.X_test['model_year'])
            print("✓ Vehicle_Age created")
        else:
            print("✗ Required column not found")
    
    def create_weight_normalized(self):
        """
        Create normalized weight feature (weight in hundreds of pounds).
        This helps with feature scaling and interpretability.
        """
        print("Creating normalized weight feature...")
        
        if 'weight' in self.X_train.columns:
            self.X_train['weight_normalized'] = self.X_train['weight'] / 100
            self.X_test['weight_normalized'] = self.X_test['weight'] / 100
            print("✓ Normalized weight created")
        else:
            print("✗ Required column not found")
    
    def create_acceleration_category(self):
        """
        Create acceleration category feature (binned acceleration).
        Low: < 10, Medium: 10-15, High: > 15
        """
        print("Creating acceleration category feature...")
        
        if 'acceleration' in self.X_train.columns:
            def categorize_acceleration(accel):
                if accel < 10:
                    return 2  # High acceleration (fast)
                elif accel < 15:
                    return 1  # Medium acceleration
                else:
                    return 0  # Low acceleration (slow)
            
            self.X_train['accel_category'] = self.X_train['acceleration'].apply(categorize_acceleration)
            self.X_test['accel_category'] = self.X_test['acceleration'].apply(categorize_acceleration)
            print("✓ Acceleration category created")
        else:
            print("✗ Required column not found")
    
    def engineer_features(self):
        """
        Execute complete feature engineering pipeline.
        
        Returns:
            tuple: Engineering X_train, X_test with new features
        """
        print("\n" + "="*60)
        print("STARTING FEATURE ENGINEERING")
        print("="*60 + "\n")
        
        self.create_power_to_weight_ratio()
        self.create_engine_size_index()
        self.create_vehicle_age()
        self.create_weight_normalized()
        self.create_acceleration_category()
        
        print(f"\nOriginal features: {len(self.original_features)}")
        print(f"New features count: {len(self.X_train.columns) - len(self.original_features)}")
        print(f"Total features: {len(self.X_train.columns)}")
        print(f"\nNew features created:")
        new_features = set(self.X_train.columns) - set(self.original_features)
        for feature in sorted(new_features):
            print(f"  - {feature}")
        
        print("\n" + "="*60)
        print("FEATURE ENGINEERING COMPLETED")
        print("="*60)
        
        return self.X_train, self.X_test
    
    def calculate_feature_importance(self, model, feature_names=None):
        """
        Calculate feature importance from a trained model.
        Supports models with feature_importances_ attribute.
        
        Args:
            model: Trained model (must have feature_importances_ attribute)
            feature_names (list): List of feature names
            
        Returns:
            pd.DataFrame: Feature importance scores sorted by importance
        """
        if not hasattr(model, 'feature_importances_'):
            print("Model doesn't support feature importance calculation")
            return None
        
        if feature_names is None:
            feature_names = list(range(len(model.feature_importances_)))
        
        importance_df = pd.DataFrame({
            'feature': feature_names,
            'importance': model.feature_importances_
        }).sort_values('importance', ascending=False)
        
        self.feature_importance_scores = importance_df
        return importance_df
    
    def get_top_features(self, top_n=10):
        """
        Get top N important features.
        
        Args:
            top_n (int): Number of top features to return
            
        Returns:
            pd.DataFrame: Top N important features
        """
        if self.feature_importance_scores is None:
            print("Feature importance scores not calculated yet")
            return None
        
        return self.feature_importance_scores.head(top_n)
    
    def get_feature_statistics(self):
        """
        Get statistics for all features.
        
        Returns:
            pd.DataFrame: Statistical summary of features
        """
        return self.X_train.describe()


def engineer_features_pipeline(X_train, X_test, y_train=None):
    """
    Convenience function to apply feature engineering in one call.
    
    Args:
        X_train (pd.DataFrame): Training features
        X_test (pd.DataFrame): Testing features
        y_train (pd.Series): Training target (optional)
        
    Returns:
        tuple: Engineered X_train, X_test
    """
    engineer = FeatureEngineer(X_train, X_test, y_train)
    return engineer.engineer_features()


if __name__ == "__main__":
    # Example usage
    print("Feature Engineering Module - Example Usage")
    
    # Create sample data
    sample_data = {
        'cylinders': [8, 4, 6],
        'displacement': [307, 113, 198],
        'horsepower': [130, 95, 95],
        'weight': [3504, 2372, 2833],
        'acceleration': [12.0, 15.0, 15.5],
        'model_year': [70, 70, 70]
    }
    
    X_train = pd.DataFrame(sample_data)
    X_test = X_train.copy()
    
    engineer = FeatureEngineer(X_train, X_test)
    X_train_eng, X_test_eng = engineer.engineer_features()
    
    print("\nFeature Statistics:")
    print(engineer.get_feature_statistics())
