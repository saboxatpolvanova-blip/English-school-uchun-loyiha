from rest_framework.viewsets import ModelViewSet
from accounts.permissions import StaffOrTeacher
from .models import Homework
from .serializers import HomeworkSerializer
class HomeworkViewSet(ModelViewSet):
    queryset=Homework.objects.select_related("group","teacher").all()
    serializer_class=HomeworkSerializer
    permission_classes=[StaffOrTeacher]
    filterset_fields=["group","teacher"]
