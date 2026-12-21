from rest_framework.viewsets import ModelViewSet
from accounts.permissions import AdminOnly,StaffOrTeacher
from .models import CourseGroup
from .serializers import GroupSerializer
class GroupViewSet(ModelViewSet):
    queryset=CourseGroup.objects.select_related("teacher","classroom").prefetch_related("students").all()
    serializer_class=GroupSerializer
    permission_classes=[AdminOnly]
    search_fields=["name","level"]
    filterset_fields=["level","active","teacher"]
