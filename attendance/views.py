from rest_framework.viewsets import ModelViewSet
from accounts.permissions import StaffOrTeacher
from .models import Attendance
from .serializers import AttendanceSerializer
class AttendanceViewSet(ModelViewSet):
    queryset=Attendance.objects.select_related("lesson","student").all()
    serializer_class=AttendanceSerializer
    permission_classes=[StaffOrTeacher]
    filterset_fields=["status","lesson","student"]
