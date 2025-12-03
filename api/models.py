from django.db import models

class Patient(models.Model):
    name = models.CharField(max_length=100, null=True, blank=True)
    age = models.IntegerField()
    sex = models.IntegerField(choices=[(0, 'Female'), (1, 'Male')])
    cp = models.IntegerField(help_text="Chest Pain Type (0-3)")
    trestbps = models.IntegerField(help_text="Resting Blood Pressure")
    chol = models.IntegerField(help_text="Serum Cholestoral in mg/dl")
    fbs = models.IntegerField(choices=[(0, 'False'), (1, 'True')], help_text="Fasting Blood Sugar > 120 mg/dl")
    restecg = models.IntegerField(help_text="Resting Electrocardiographic Results (0-2)")
    thalach = models.IntegerField(help_text="Maximum Heart Rate Achieved")
    exang = models.IntegerField(choices=[(0, 'No'), (1, 'Yes')], help_text="Exercise Induced Angina")
    oldpeak = models.FloatField(help_text="ST depression induced by exercise relative to rest")
    slope = models.IntegerField(help_text="Slope of the peak exercise ST segment (0-2)")
    ca = models.IntegerField(help_text="Number of major vessels (0-3) colored by flourosopy")
    thal = models.IntegerField(help_text="Thalassemia (0-3)")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Patient {self.id} - Age {self.age}"

class DiagnosisRecord(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='diagnoses')
    prediction = models.IntegerField(help_text="0: No Disease, 1: Disease")
    probability = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Diagnosis for Patient {self.patient.id}: {self.prediction}"
