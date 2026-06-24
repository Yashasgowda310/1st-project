"""
Model Evaluation Module

This module evaluates trained models and compares their performance metrics.
"""

import pandas as pd
import numpy as np
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
import warnings
warnings.filterwarnings('ignore')


class ModelEvaluator:
    """
    A class to evaluate and compare multiple regression models.
    
    Metrics calculated:
    - MSE (Mean Squared Error)
    - RMSE (Root Mean Squared Error)
    - MAE (Mean Absolute Error)
    - R² Score (Coefficient of Determination)
    """
    
    def __init__(self, models, X_test, y_test):
        """
        Initialize the ModelEvaluator.
        
        Args:
            models (dict): Dictionary of trained models
            X_test (pd.DataFrame): Test features
            y_test (pd.Series): Test target values
        """
        self.models = models
        self.X_test = X_test
        self.y_test = y_test
        self.results = None
        self.best_model_name = None
        self.best_model = None
        
    def evaluate_model(self, model_name, model):
        """
        Evaluate a single model and calculate metrics.
        
        Args:
            model_name (str): Name of the model
            model: Trained model object
            
        Returns:
            dict: Dictionary containing evaluation metrics
        """
        try:
            # Make predictions
            y_pred = model.predict(self.X_test)
            
            # Calculate metrics
            mse = mean_squared_error(self.y_test, y_pred)
            rmse = np.sqrt(mse)
            mae = mean_absolute_error(self.y_test, y_pred)
            r2 = r2_score(self.y_test, y_pred)
            
            metrics = {
                'Model': model_name,
                'MSE': round(mse, 4),
                'RMSE': round(rmse, 4),
                'MAE': round(mae, 4),
                'R² Score': round(r2, 4),
                'Predictions': y_pred
            }
            
            return metrics
        except Exception as e:
            print(f"Error evaluating {model_name}: {str(e)}")
            return None
    
    def evaluate_all_models(self):
        """
        Evaluate all trained models and create comparison results.
        
        Returns:
            pd.DataFrame: Comparison table of all models
        """
        print("\n" + "="*60)
        print("EVALUATING ALL MODELS")
        print("="*60)
        
        results_list = []
        
        for model_name, model in self.models.items():
            print(f"\nEvaluating {model_name}...")
            metrics = self.evaluate_model(model_name, model)
            
            if metrics:
                results_list.append({k: v for k, v in metrics.items() if k != 'Predictions'})
                print(f"  MSE:       {metrics['MSE']}")
                print(f"  RMSE:      {metrics['RMSE']}")
                print(f"  MAE:       {metrics['MAE']}")
                print(f"  R² Score:  {metrics['R² Score']}")
        
        # Create results dataframe
        self.results = pd.DataFrame(results_list)
        
        # Find best model
        self._find_best_model()
        
        print("\n" + "="*60)
        print("EVALUATION COMPLETED")
        print("="*60)
        
        return self.results
    
    def _find_best_model(self):
        """
        Find the best model based on R² Score (primary) and RMSE (secondary).
        """
        if self.results is None or len(self.results) == 0:
            return
        
        # Sort by R² Score (descending) and RMSE (ascending)
        sorted_results = self.results.sort_values(
            by=['R² Score', 'RMSE'],
            ascending=[False, True]
        )
        
        best_model_name = sorted_results.iloc[0]['Model']
        self.best_model_name = best_model_name
        self.best_model = self.models[best_model_name]
        
        print(f"\n{'='*60}")
        print(f"BEST MODEL: {best_model_name}")
        print(f"R² Score: {sorted_results.iloc[0]['R² Score']}")
        print(f"RMSE: {sorted_results.iloc[0]['RMSE']}")
        print(f"{'='*60}")
    
    def get_best_model(self):
        """
        Get the best performing model.
        
        Returns:
            tuple: (model_name, model) of the best model
        """
        if self.best_model_name is None:
            self.evaluate_all_models()
        
        return self.best_model_name, self.best_model
    
    def get_results_summary(self):
        """
        Get a formatted summary of all model results.
        
        Returns:
            pd.DataFrame: Sorted results by R² Score
        """
        if self.results is None:
            return None
        
        return self.results.sort_values('R² Score', ascending=False)
    
    def get_model_predictions(self, model_name):
        """
        Get predictions for a specific model.
        
        Args:
            model_name (str): Name of the model
            
        Returns:
            np.array: Predictions
        """
        if model_name not in self.models:
            print(f"Model '{model_name}' not found")
            return None
        
        model = self.models[model_name]
        return model.predict(self.X_test)
    
    def calculate_residuals(self, model_name):
        """
        Calculate residuals (prediction errors) for a model.
        
        Args:
            model_name (str): Name of the model
            
        Returns:
            np.array: Residuals (actual - predicted)
        """
        predictions = self.get_model_predictions(model_name)
        if predictions is None:
            return None
        
        residuals = self.y_test.values - predictions
        return residuals
    
    def get_residual_statistics(self, model_name):
        """
        Get statistical summary of residuals.
        
        Args:
            model_name (str): Name of the model
            
        Returns:
            dict: Residual statistics
        """
        residuals = self.calculate_residuals(model_name)
        if residuals is None:
            return None
        
        stats = {
            'Mean': round(np.mean(residuals), 4),
            'Std Dev': round(np.std(residuals), 4),
            'Min': round(np.min(residuals), 4),
            'Max': round(np.max(residuals), 4),
            'Median': round(np.median(residuals), 4)
        }
        
        return stats
    
    def print_detailed_comparison(self):
        """
        Print a detailed comparison table of all models.
        """
        if self.results is None:
            self.evaluate_all_models()
        
        print("\n" + "="*80)
        print("MODEL PERFORMANCE COMPARISON")
        print("="*80)
        
        # Sort by R² Score
        sorted_results = self.results.sort_values('R² Score', ascending=False)
        
        print("\n{:<20} {:<12} {:<12} {:<12} {:<12}".format(
            'Model', 'MSE', 'RMSE', 'MAE', 'R² Score'
        ))
        print("-" * 80)
        
        for idx, row in sorted_results.iterrows():
            print("{:<20} {:<12.4f} {:<12.4f} {:<12.4f} {:<12.4f}".format(
                row['Model'],
                row['MSE'],
                row['RMSE'],
                row['MAE'],
                row['R² Score']
            ))
        
        print("\n" + "="*80)


def evaluate_models(models, X_test, y_test):
    """
    Convenience function to evaluate all models in one call.
    
    Args:
        models (dict): Dictionary of trained models
        X_test (pd.DataFrame): Test features
        y_test (pd.Series): Test target values
        
    Returns:
        tuple: (results_df, best_model_name, best_model)
    """
    evaluator = ModelEvaluator(models, X_test, y_test)
    results = evaluator.evaluate_all_models()
    best_model_name, best_model = evaluator.get_best_model()
    
    return results, best_model_name, best_model


if __name__ == "__main__":
    # Example usage
    print("Model Evaluation Module - Example Usage")
    
    # Create sample data
    np.random.seed(42)
    X_test = pd.DataFrame({
        'cylinders': np.random.randint(3, 9, 20),
        'displacement': np.random.rand(20) * 400,
        'horsepower': np.random.rand(20) * 200,
        'weight': np.random.rand(20) * 5000,
        'acceleration': np.random.rand(20) * 25,
        'model_year': np.random.randint(70, 83, 20)
    })
    
    y_test = 10 + 0.5 * X_test['weight']/1000 - 0.2 * X_test['cylinders'] + np.random.rand(20) * 5
    
    # Create dummy models for testing
    from sklearn.linear_model import LinearRegression
    
    model1 = LinearRegression()
    model1.fit(X_test, y_test)
    
    models = {'Test Model': model1}
    
    evaluator = ModelEvaluator(models, X_test, y_test)
    results = evaluator.evaluate_all_models()
    
    print("\nResults Summary:")
    print(results)
