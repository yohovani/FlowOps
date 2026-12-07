
from rest_framework import viewsets

from .models import Automation
from .serializers import AutomationSerializer


class AutomationViewSet(viewsets.ModelViewSet):

    queryset = Automation.objects.all().order_by("-created_at")
    serializer_class = AutomationSerializer
