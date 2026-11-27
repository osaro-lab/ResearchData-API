from rest_framework import viewsets
from rest_framework.permissions import AllowAny
from .models import Dataset
from .serializers import DatasetSerializer

class DatasetViewSet(viewsets.ModelViewSet):
    queryset = Dataset.objects.all()
    serializer_class = DatasetSerializer
    permission_classes = [AllowAny]
    search_fields = ["title", "description", "source"]
    ordering_fields = ["created_at", "title", "record_count"]
