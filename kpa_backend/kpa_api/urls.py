from django.urls import path
from .views import WheelSpecificationListCreateView

urlpatterns = [
    path('wheel-specifications', WheelSpecificationListCreateView.as_view(), name='wheel-specifications'),
]
