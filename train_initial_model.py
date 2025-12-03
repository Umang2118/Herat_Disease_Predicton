import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'disease_predictor.settings')
django.setup()

from api.services import PredictionModelHandler

if __name__ == '__main__':
    print("Training model...")
    handler = PredictionModelHandler()
    accuracy = handler.train_model()
    print(f"Training complete. Accuracy: {accuracy}")
