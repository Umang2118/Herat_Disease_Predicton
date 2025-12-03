from django.core.management.base import BaseCommand
from api.services import PredictionModelHandler
import os

class Command(BaseCommand):
    help = 'Retrain the heart disease prediction model using a CSV file'

    def add_arguments(self, parser):
        parser.add_argument('--file', type=str, help='Path to the CSV file containing training data')

    def handle(self, *args, **options):
        csv_path = options['file']
        
        if csv_path and not os.path.exists(csv_path):
            self.stdout.write(self.style.ERROR(f'File not found: {csv_path}'))
            return

        handler = PredictionModelHandler()
        try:
            accuracy = handler.train_model(csv_path)
            self.stdout.write(self.style.SUCCESS(f'Successfully trained model. Accuracy: {accuracy:.4f}'))
        except Exception as e:
            self.stdout.write(self.style.ERROR(f'Error training model: {str(e)}'))
