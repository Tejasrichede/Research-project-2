import pickle
import os
from functools import lru_cache

import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor, RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, accuracy_score

class CropForecastModel:
    def __init__(self, model_path="models/crop_forecast_model.pkl", force_retrain=True):
        self.model_path = model_path
        self.yield_model = None
        self.demand_model = None
        self.risk_model = None
        self.encoders = {}
        os.makedirs(os.path.dirname(model_path), exist_ok=True)

        if os.path.exists(model_path) and not force_retrain:
            self.load_model()
        else:
            self.train_model()
    
    def train_model(self):
        """Train the Random Forest models with synthetic data"""
        print("Training models with synthetic data...")
        
        # Generate synthetic training data
        n_samples = 500
        np.random.seed(42)
        
        crops = ['Rice', 'Wheat', 'Maize', 'Millet', 'Sorghum', 'Pulses']
        seasons = ['Kharif', 'Rabi', 'Summer']
        soil_types = ['Loamy', 'Sandy', 'Clay', 'Silty']
        irrigation_types = ['Drip', 'Flood', 'Sprinkler', 'Rainfed']
        
        data = {
            'farm_area': np.random.uniform(0.5, 10, n_samples),
            'rainfall': np.random.uniform(400, 2000, n_samples),
            'temperature': np.random.uniform(15, 35, n_samples),
            'humidity': np.random.uniform(40, 90, n_samples),
            'soil_type': np.random.choice(soil_types, n_samples),
            'irrigation_type': np.random.choice(irrigation_types, n_samples),
            'fertilizer_usage': np.random.uniform(0, 200, n_samples),
            'previous_yield': np.random.uniform(1, 5, n_samples),
            'crop_type': np.random.choice(crops, n_samples),
            'season': np.random.choice(seasons, n_samples),
        }
        
        df = pd.DataFrame(data)
        
        # Generate target variables
        df['predicted_yield'] = (
            df['farm_area'] * 1.5 +
            df['rainfall'] * 0.003 +
            df['temperature'] * 0.05 +
            df['humidity'] * 0.02 +
            df['fertilizer_usage'] * 0.01 +
            df['previous_yield'] * 0.8 +
            np.random.normal(0, 0.5, n_samples)
        )
        df['predicted_yield'] = df['predicted_yield'].clip(0.5, 8)
        
        # Create demand labels (High, Medium, Low) with robust threshold handling
        q_vals = df['predicted_yield'].quantile([0.3, 0.7]).sort_values().tolist()
        if q_vals[0] == q_vals[1]:
            q_vals = [df['predicted_yield'].min(), df['predicted_yield'].max()]
        demand_threshold_low, demand_threshold_high = q_vals
        df['demand'] = pd.cut(df['predicted_yield'],
                              bins=[-np.inf, demand_threshold_low, demand_threshold_high, np.inf],
                              labels=['Low', 'Medium', 'High'],
                              duplicates='drop')

        # Create risk labels using real crop-risk conditions instead of yield alone
        def compute_risk(row):
            score = 0
            if row['rainfall'] < 500:
                score += 3
            elif row['rainfall'] < 700:
                score += 1

            if row['humidity'] < 45:
                score += 2
            elif row['humidity'] > 80:
                score += 1

            if row['temperature'] < 20 or row['temperature'] > 32:
                score += 2

            if row['irrigation_type'] == 'Rainfed':
                score += 2
            elif row['irrigation_type'] == 'Flood':
                score += 1

            if row['soil_type'] in ['Sandy', 'Clay']:
                score += 1

            if row['fertilizer_usage'] < 60:
                score += 1

            if row['previous_yield'] < 2:
                score += 2

            if score >= 7:
                return 'High'
            if score >= 3:
                return 'Medium'
            return 'Low'

        df['risk'] = df.apply(compute_risk, axis=1)

        # Encode categorical variables
        categorical_cols = ['soil_type', 'irrigation_type', 'crop_type', 'season']
        for col in categorical_cols:
            self.encoders[col] = LabelEncoder()
            df[col] = self.encoders[col].fit_transform(df[col])
        
        # Prepare features
        X = df.drop(['predicted_yield', 'demand', 'risk'], axis=1)
        y_yield = df['predicted_yield']
        y_demand = df['demand']
        y_risk = df['risk']
        
        # Train models
        self.yield_model = RandomForestRegressor(n_estimators=100, max_depth=15, random_state=42)
        self.yield_model.fit(X, y_yield)
        
        self.demand_model = RandomForestClassifier(n_estimators=100, max_depth=15, random_state=42)
        self.demand_model.fit(X, y_demand)
        
        self.risk_model = RandomForestClassifier(n_estimators=100, max_depth=15, random_state=42)
        self.risk_model.fit(X, y_risk)
        
        # Save model
        self.save_model()
        print("Models trained and saved successfully!")
    
    def save_model(self):
        """Save trained models to disk"""
        model_data = {
            'yield_model': self.yield_model,
            'demand_model': self.demand_model,
            'risk_model': self.risk_model,
            'encoders': self.encoders
        }
        with open(self.model_path, 'wb') as f:
            pickle.dump(model_data, f)
    
    def load_model(self):
        """Load trained models from disk"""
        with open(self.model_path, 'rb') as f:
            model_data = pickle.load(f)
        self.yield_model = model_data['yield_model']
        self.demand_model = model_data['demand_model']
        self.risk_model = model_data['risk_model']
        self.encoders = model_data['encoders']
    
    def predict(self, input_data):
        """Make predictions for crop forecast"""
        # Prepare input
        features = pd.DataFrame([{
            'farm_area': input_data['farm_area'],
            'rainfall': input_data['rainfall'],
            'temperature': input_data['temperature'],
            'humidity': input_data['humidity'],
            'soil_type': self.encoders['soil_type'].transform([input_data['soil_type']])[0],
            'irrigation_type': self.encoders['irrigation_type'].transform([input_data['irrigation_type']])[0],
            'fertilizer_usage': input_data['fertilizer_usage'],
            'previous_yield': input_data['previous_yield'],
            'crop_type': self.encoders['crop_type'].transform([input_data['crop_type']])[0],
            'season': self.encoders['season'].transform([input_data['season']])[0],
        }])
        
        # Make predictions
        yield_pred = self.yield_model.predict(features)[0]
        demand_pred = self.demand_model.predict(features)[0]
        risk_pred = self.risk_model.predict(features)[0]
        
        # Get confidence scores
        demand_proba = max(self.demand_model.predict_proba(features)[0]) * 100
        risk_proba = max(self.risk_model.predict_proba(features)[0]) * 100
        
        confidence = (demand_proba + risk_proba) / 2
        
        return {
            'predicted_yield': max(0.5, round(yield_pred, 2)),
            'demand_prediction': demand_pred,
            'risk_level': risk_pred,
            'confidence_score': round(confidence, 2)
        }


@lru_cache(maxsize=1)
def get_crop_forecast_model():
    """Return the one persisted forecast model shared by every prediction page."""
    return CropForecastModel(force_retrain=False)
