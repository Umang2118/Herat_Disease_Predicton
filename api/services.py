import os
import joblib
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
from django.conf import settings

class PredictionModelHandler:
    def __init__(self):
        self.model_path = os.path.join(settings.BASE_DIR, 'ml_models', 'heart_disease_model.pkl')
        self.model = self.load_model()

    def load_model(self):
        if os.path.exists(self.model_path):
            return joblib.load(self.model_path)
        return None

    def train_model(self, csv_path=None):
        if csv_path and os.path.exists(csv_path):
            print(f"Loading data from {csv_path}...")
            df = pd.read_csv(csv_path)
            # Basic validation to ensure required columns exist
            required_columns = ['age', 'sex', 'cp', 'trestbps', 'chol', 'fbs', 'restecg', 'thalach', 'exang', 'oldpeak', 'slope', 'ca', 'thal', 'target']
            missing_cols = [col for col in required_columns if col not in df.columns]
            if missing_cols:
                raise ValueError(f"The following required columns are missing from the CSV: {missing_cols}")
        else:
            print("No CSV path provided or file not found. Using synthetic data.")
            # Generate synthetic heart disease dataset
            # Features: age, sex, cp (chest pain), trestbps (resting bp), chol (cholesterol), fbs (fasting blood sugar), restecg, thalach (max heart rate), exang (exercise angina), oldpeak, slope, ca, thal
            np.random.seed(42)
            n_samples = 1000
            
            data = {
                'age': np.random.randint(29, 77, n_samples),
                'sex': np.random.randint(0, 2, n_samples),
                'cp': np.random.randint(0, 4, n_samples),
                'trestbps': np.random.randint(94, 200, n_samples),
                'chol': np.random.randint(126, 564, n_samples),
                'fbs': np.random.randint(0, 2, n_samples),
                'restecg': np.random.randint(0, 3, n_samples),
                'thalach': np.random.randint(71, 202, n_samples),
                'exang': np.random.randint(0, 2, n_samples),
                'oldpeak': np.random.uniform(0, 6.2, n_samples),
                'slope': np.random.randint(0, 3, n_samples),
                'ca': np.random.randint(0, 5, n_samples),
                'thal': np.random.randint(0, 4, n_samples),
                'target': np.random.randint(0, 2, n_samples) # 0: No Disease, 1: Disease
            }
            
            df = pd.DataFrame(data)
        
        X = df.drop('target', axis=1)
        y = df['target']
        
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
        
        self.model = RandomForestClassifier(n_estimators=100, random_state=42)
        self.model.fit(X_train, y_train)
        
        y_pred = self.model.predict(X_test)
        accuracy = accuracy_score(y_test, y_pred)
        print(f"Model trained with accuracy: {accuracy}")
        
        joblib.dump(self.model, self.model_path)
        return accuracy

    def predict(self, input_data):
        if not self.model:
            raise Exception("Model not loaded. Train the model first.")
        
        # Ensure input_data is in the correct format (list of lists or 2D array)
        # input_data should be a dictionary matching the features
        
        # Expected order of features
        feature_order = ['age', 'sex', 'cp', 'trestbps', 'chol', 'fbs', 'restecg', 'thalach', 'exang', 'oldpeak', 'slope', 'ca', 'thal']
        
        features = [input_data.get(f, 0) for f in feature_order]
        
        prediction = self.model.predict([features])
        probability = self.model.predict_proba([features])
        
        return {
            'prediction': int(prediction[0]),
            'probability': float(max(probability[0]))
        }
