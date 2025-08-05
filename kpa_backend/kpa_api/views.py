from rest_framework.generics import ListCreateAPIView
from .models import WheelSpecification
from .serializers import WheelSpecificationSerializer

#View for POST and GET requests on WheelSpecification
class WheelSpecificationListCreateView(ListCreateAPIView):
    queryset = WheelSpecification.objects.all().order_by('-created_at')
    serializer_class = WheelSpecificationSerializer