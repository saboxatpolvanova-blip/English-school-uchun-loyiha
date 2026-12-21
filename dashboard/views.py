from django.contrib.auth import get_user_model
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from students.models import StudentProfile
from teachers.models import TeacherProfile
from groups_app.models import CourseGroup,Lesson
from attendance.models import Attendance
from payments.models import Payment
from homework.models import HomeworkSubmission
from django.db.models import Sum
from django.utils import timezone
class DashboardStatsView(APIView):
    permission_classes=[IsAuthenticated]
    def get(self,request):
        today=timezone.localdate()
        return Response({"students_total":StudentProfile.objects.count(),
        "students_active":StudentProfile.objects.filter(status="active").count(),
        "teachers_total":TeacherProfile.objects.count(),"groups_total":CourseGroup.objects.filter(active=True).count(),
        "lessons_today":Lesson.objects.filter(date=today).count(),
        "attendance_today":Attendance.objects.filter(lesson__date=today,status="present").count(),
        "absent_today":Attendance.objects.filter(lesson__date=today,status="absent").count(),
        "homework_submissions":HomeworkSubmission.objects.count(),
        "payments_recorded":Payment.objects.aggregate(total=Sum("amount"))["total"] or 0})
