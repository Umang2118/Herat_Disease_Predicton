from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .serializers import PredictionInputSerializer, DiagnosisRecordSerializer
from .services import PredictionModelHandler
from .models import Patient, DiagnosisRecord

class PredictView(APIView):
    def post(self, request):
        serializer = PredictionInputSerializer(data=request.data)
        if serializer.is_valid():
            data = serializer.validated_data.copy()
            patient_name = data.pop('patient_name', None)
            
            # Save Patient Data
            patient = Patient.objects.create(name=patient_name, **data)
            
            # Get Prediction
            handler = PredictionModelHandler()
            try:
                result = handler.predict(data)
            except Exception as e:
                return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
            
            # Save Diagnosis
            diagnosis = DiagnosisRecord.objects.create(
                patient=patient,
                prediction=result['prediction'],
                probability=result['probability']
            )
            
            return Response({
                'patient_id': patient.id,
                'prediction': result['prediction'],
                'probability': result['probability'],
                'message': 'Prediction successful'
            }, status=status.HTTP_200_OK)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class StatsView(APIView):
    def get(self, request):
        total = DiagnosisRecord.objects.count()
        positive = DiagnosisRecord.objects.filter(prediction=1).count()
        negative = DiagnosisRecord.objects.filter(prediction=0).count()
        # Assuming High Risk is the same as Positive for this context, or we could define a probability threshold
        high_risk = positive 
        
        return Response({
            'total': total,
            'high_risk': high_risk,
            'positive': positive,
            'negative': negative
        })
