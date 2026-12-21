from rest_framework.viewsets import ModelViewSet
from accounts.permissions import AdminOnly
from .models import TeacherProfile
from .serializers import TeacherSerializer
class TeacherViewSet(ModelViewSet):
    queryset=TeacherProfile.objects.select_related("user").all()
    serializer_class=TeacherSerializer
    permission_classes=[AdminOnly]
