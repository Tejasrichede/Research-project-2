import sqlite3
import pandas as pd
import os
from datetime import datetime
import json

class Database:
    def __init__(self, db_path="data/crop_forecasts.db"):
        self.db_path = db_path
        os.makedirs(os.path.dirname(db_path), exist_ok=True)
        self.init_db()
    
    def init_db(self):
        """Initialize database with required tables"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS predictions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                farmer_name TEXT,
                country TEXT,
                state TEXT,
                district TEXT,
                village TEXT,
                crop_type TEXT,
                farm_area REAL,
                rainfall REAL,
                temperature REAL,
                humidity REAL,
                season TEXT,
                soil_type TEXT,
                irrigation_type TEXT,
                fertilizer_usage REAL,
                previous_yield REAL,
                predicted_yield REAL,
                demand_prediction TEXT,
                risk_level TEXT,
                confidence_score REAL,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                recommendations TEXT
            )
        ''')
        existing_columns = {row[1] for row in cursor.execute("PRAGMA table_info(predictions)")}
        for column in ('country', 'state', 'district'):
            if column not in existing_columns:
                cursor.execute(f'ALTER TABLE predictions ADD COLUMN {column} TEXT')
        conn.commit()
        conn.close()
    
    def save_prediction(self, data):
        """Save a prediction to the database"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO predictions (
                farmer_name, country, state, district, village, crop_type, farm_area, rainfall,
                temperature, humidity, season, soil_type, irrigation_type,
                fertilizer_usage, previous_yield, predicted_yield,
                demand_prediction, risk_level, confidence_score, recommendations
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            data['farmer_name'],
            data['country'],
            data['state'],
            data['district'],
            data['village'],
            data['crop_type'],
            data['farm_area'],
            data['rainfall'],
            data['temperature'],
            data['humidity'],
            data['season'],
            data['soil_type'],
            data['irrigation_type'],
            data['fertilizer_usage'],
            data['previous_yield'],
            data['predicted_yield'],
            data['demand_prediction'],
            data['risk_level'],
            data['confidence_score'],
            json.dumps(data['recommendations'])
        ))
        conn.commit()
        conn.close()
    
    def get_all_predictions(self):
        """Retrieve all predictions"""
        conn = sqlite3.connect(self.db_path)
        df = pd.read_sql_query("SELECT * FROM predictions ORDER BY timestamp DESC", conn)
        conn.close()
        return df
    
    def get_statistics(self):
        """Get overall statistics"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute("SELECT COUNT(*) FROM predictions")
        total = cursor.fetchone()[0]
        
        cursor.execute("SELECT AVG(predicted_yield) FROM predictions")
        avg_yield = cursor.fetchone()[0]
        
        cursor.execute("SELECT crop_type, COUNT(*) as count FROM predictions GROUP BY crop_type ORDER BY count DESC LIMIT 1")
        most_crop = cursor.fetchone()
        
        cursor.execute("SELECT risk_level, COUNT(*) as count FROM predictions GROUP BY risk_level")
        risk_dist = cursor.fetchall()
        
        conn.close()
        
        return {
            'total': total,
            'avg_yield': avg_yield or 0,
            'most_crop': most_crop[0] if most_crop else "N/A",
            'risk_distribution': dict(risk_dist)
        }
    
    def export_csv(self, filename="forecast_history.csv"):
        """Export predictions to CSV"""
        df = self.get_all_predictions()
        df.to_csv(filename, index=False)
        return filename
