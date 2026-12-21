from django.db import models
from core.models import TimeStampedModel
class Attendance(TimeStampedModel):
    STATUS=[("present","Present"),("absent","Absent"),("late","Late"),("excused","Excused")]
    lesson=models.ForeignKey("groups_app.Lesson",on_delete=models.CASCADE,related_name="attendance")
    student=models.ForeignKey("students.StudentProfile",on_delete=models.CASCADE)
    status=models.CharField(max_length=10,choices=STATUS)
    check_in=models.DateTimeField(null=True,blank=True)
    check_out=models.DateTimeField(null=True,blank=True)
    note=models.CharField(max_length=250,blank=True)
    class Meta: constraints=[models.UniqueConstraint(fields=["lesson","student"],name="unique_attendance_per_lesson")]
