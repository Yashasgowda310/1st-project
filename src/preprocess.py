"""
Data Preprocessing Module

This module handles data loading, cleaning, and preparation for ML modeling.
"""

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
import warnings
warnings.filterwarnings('ignore')


class DataPreprocessor:
    """
    A class to handle data preprocessing tasks including:
    - Loading data
    - Handling missing values
    - Data cleaning and transformation
    - Feature scaling
    - Train-test split
    """
    
    def __init__(self, filepath):
        """
        Initialize the DataPreprocessor with dataset path.
        
        Args:
            filepath (str): Path to the CSV file
        """
        self.filepath = filepath
        self.df = None
        self.X_train = None
        self.X_test = None
        self.y_train = None
        self.y_test = None
        self.scaler = StandardScaler()
        
    def load_data(self):
        """
        Load the dataset from CSV file.
        
        Returns:
            pd.DataFrame: Loaded dataset
        """
        print(f"Loading data from {self.filepath}...")
        self.df = pd.read_csv(self.filepath)
        print(f"Dataset shape: {self.df.shape}")
        return self.df
    
    def get_dataset_overview(self):
        """
        Get overview of the dataset.
        
        Returns:
            dict: Dataset information
        """
        overview = {
            'shape': self.df.shape,
            'columns': list(self.df.columns),
            'dtypes': self.df.dtypes.to_dict(),
            'missing_values': self.df.isnull().sum().to_dict(),
            'duplicates': self.df.duplicated().sum()
        }
        return overview
    
    def handle_missing_values(self):
        """
        Handle missing values in the dataset.
        Strategy: Fill numeric missing values with median, drop rows if too many missing.
        """
        print("\nHandling missing values...")
        
        # Check for missing values
        missing = self.df.isnull().sum()
        if missing.sum() > 0:
            print(f"Missing values found:\n{missing[missing > 0]}")
            
            # For numeric columns, fill with median
            numeric_cols = self.df.select_dtypes(include=[np.number]).columns
            for col in numeric_cols:
                if self.df[col].isnull().sum() > 0:
                    median_val = self.df[col].median()
                    self.df[col].fillna(median_val, inplace=True)
                    print(f"Filled {col} missing values with median: {median_val}")
        
        print("Missing values handled successfully")
    
    def convert_horsepower_to_numeric(self):
        """
        Convert horsepower column to numeric (in case it contains non-numeric values).
        """
        print("\nConverting horsepower to numeric...")
        self.df['horsepower'] = pd.to_numeric(self.df['horsepower'], errors='coerce')
        
        # Fill any NaN values with median
        if self.df['horsepower'].isnull().sum() > 0:
            self.df['horsepower'].fillna(self.df['horsepower'].median(), inplace=True)
        
        print("Horsepower converted successfully")
    
    def remove_car_name(self):
        """
        Remove car name column as it's not useful for ML models.
        """
        print("\nRemoving car_name column...")
        if 'car_name' in self.df.columns:
            self.df.drop('car_name', axis=1, inplace=True)
            print("Car name column removed")
    
    def encode_origin(self):
        """
        Encode origin column using one-hot encoding.
        Origin: 1=USA, 2=Europe, 3=Japan
        """
        print("\nEncoding origin column...")
        if 'origin' in self.df.columns:
            origin_mapping = {1: 'USA', 2: 'Europe', 3: 'Japan'}
            self.df['origin_name'] = self.df['origin'].map(origin_mapping)
            
            # One-hot encoding
            origin_encoded = pd.get_dummies(self.df['origin_name'], prefix='origin', drop_first=True)
            self.df = pd.concat([self.df, origin_encoded], axis=1)
            
            # Drop original columns
            self.df.drop(['origin', 'origin_name'], axis=1, inplace=True)
            print("Origin column encoded successfully")
    
    def check_duplicates(self):
        """
        Check for duplicate rows in the dataset.
        
        Returns:
            int: Number of duplicate rows
        """
        print("\nChecking for duplicates...")
        duplicates = self.df.duplicated().sum()
        print(f"Number of duplicate rows: {duplicates}")
        
        if duplicates > 0:
            self.df.drop_duplicates(inplace=True)
            print(f"Removed {duplicates} duplicate rows")
        
        return duplicates
    
    def get_correlation_analysis(self):
        """
        Perform correlation analysis on numeric features.
        
        Returns:
            pd.DataFrame: Correlation matrix
        """
        print("\nPerforming correlation analysis...")
        numeric_df = self.df.select_dtypes(include=[np.number])
        correlation = numeric_df.corr()
        return correlation
    
    def split_data(self, test_size=0.2, random_state=42):
        """
        Split data into train and test sets.
        
        Args:
            test_size (float): Proportion of test set (default: 0.2 for 80:20 split)
            random_state (int): Random seed for reproducibility
        """
        print(f"\nSplitting data into {100*(1-test_size):.0f}:{100*test_size:.0f} ratio...")
        
        # Separate features and target
        X = self.df.drop('mpg', axis=1)
        y = self.df['mpg']
        
        # Split into train and test
        self.X_train, self.X_test, self.y_train, self.y_test = train_test_split(
            X, y, test_size=test_size, random_state=random_state
        )
        
        print(f"Training set size: {self.X_train.shape[0]}")
        print(f"Test set size: {self.X_test.shape[0]}")
    
    def scale_features(self):
        """
        Scale features using StandardScaler for better model performance.
        
        Returns:
            tuple: Scaled X_train, X_test
        """
        print("\nScaling features using StandardScaler...")
        
        self.X_train_scaled = self.scaler.fit_transform(self.X_train)
        self.X_test_scaled = self.scaler.transform(self.X_test)
        
        # Convert back to DataFrame for consistency
        feature_names = self.X_train.columns
        self.X_train_scaled = pd.DataFrame(self.X_train_scaled, columns=feature_names)
        self.X_test_scaled = pd.DataFrame(self.X_test_scaled, columns=feature_names)
        
        print("Features scaled successfully")
        return self.X_train_scaled, self.X_test_scaled
    
    def preprocess(self):
        """
        Execute complete preprocessing pipeline.
        
        Returns:
            tuple: Preprocessed train and test data (X_train, X_test, y_train, y_test)
        """
        print("="*60)
        print("STARTING DATA PREPROCESSING")
        print("="*60)
        
        self.load_data()
        self.handle_missing_values()
        self.convert_horsepower_to_numeric()
        self.remove_car_name()
        self.encode_origin()
        self.check_duplicates()
        
        print(f"\nProcessed dataset shape: {self.df.shape}")
        
        self.split_data()
        self.scale_features()
        
        print("\n" + "="*60)
        print("PREPROCESSING COMPLETED SUCCESSFULLY")
        print("="*60)
        
        return self.X_train_scaled, self.X_test_scaled, self.y_train, self.y_test


def get_preprocessed_data(filepath, test_size=0.2):
    """
    Convenience function to get preprocessed data in one call.
    
    Args:
        filepath (str): Path to the dataset CSV
        test_size (float): Test set proportion
        
    Returns:
        tuple: X_train, X_test, y_train, y_test (scaled)
    """
    preprocessor = DataPreprocessor(filepath)
    return preprocessor.preprocess()


if __name__ == "__main__":
    # Example usage
    preprocessor = DataPreprocessor('dataset/auto-mpg.csv')
    X_train, X_test, y_train, y_test = preprocessor.preprocess()
    
    print("\nDataset Overview:")
    print(preprocessor.get_dataset_overview())
    
    print("\nCorrelation Analysis:")
    print(preprocessor.get_correlation_analysis())
