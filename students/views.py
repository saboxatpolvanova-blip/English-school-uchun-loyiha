from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated
from accounts.permissions import AdminOnly,StaffOrTeacher
from .models import StudentProfile
from .serializers import StudentSerializer
class StudentViewSet(ModelViewSet):
    queryset=StudentProfile.objects.select_related("user").all()
    serializer_class=StudentSerializer
    permission_classes=[IsAuthenticated,AdminOnly]
    search_fields=["user__first_name","user__last_name","user__phone"]
    filterset_fields=["level","status"]
