from django.urls import path
from .views import PredictView, StatsView

urlpatterns = [
    path('predict/', PredictView.as_view(), name='predict'),
    path('stats/', StatsView.as_view(), name='stats'),
]
