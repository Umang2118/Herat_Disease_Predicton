from django.shortcuts import render
from api.models import Patient

def index(request):
    return render(request, 'web/index.html')

def history(request):
    patients = Patient.objects.prefetch_related('diagnoses').order_by('-created_at')
    return render(request, 'web/history.html', {'patients': patients})
