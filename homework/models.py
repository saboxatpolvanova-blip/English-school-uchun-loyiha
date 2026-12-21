from django.db import models
from django.conf import settings
from core.models import TimeStampedModel
class Homework(TimeStampedModel):
    group=models.ForeignKey("groups_app.CourseGroup",on_delete=models.CASCADE,related_name="homeworks")
    teacher=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.PROTECT)
    title=models.CharField(max_length=200)
    description=models.TextField()
    attachment=models.FileField(upload_to="homework/",blank=True)
    deadline=models.DateTimeField()
    max_score=models.PositiveSmallIntegerField(default=100)
    def __str__(self): return self.title
class HomeworkSubmission(TimeStampedModel):
    STATUS=[("assigned","Assigned"),("in_progress","In Progress"),("submitted","Submitted"),("checked","Checked"),("late","Late"),("missing","Missing")]
    homework=models.ForeignKey(Homework,on_delete=models.CASCADE,related_name="submissions")
    student=models.ForeignKey("students.StudentProfile",on_delete=models.CASCADE)
    answer=models.TextField(blank=True)
    file=models.FileField(upload_to="submissions/",blank=True)
    status=models.CharField(max_length=15,choices=STATUS,default="assigned")
    submitted_at=models.DateTimeField(null=True,blank=True)
    class Meta: constraints=[models.UniqueConstraint(fields=["homework","student"],name="unique_homework_student")]
class HomeworkGrade(TimeStampedModel):
    submission=models.OneToOneField(HomeworkSubmission,on_delete=models.CASCADE,related_name="grade")
    score=models.PositiveSmallIntegerField()
    feedback=models.TextField(blank=True)
    graded_by=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.PROTECT)
