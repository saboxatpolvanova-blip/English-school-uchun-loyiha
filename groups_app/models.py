from django.db import models
from django.conf import settings
from core.models import TimeStampedModel
class Classroom(TimeStampedModel):
    name=models.CharField(max_length=50)
    capacity=models.PositiveIntegerField(default=15)
    def __str__(self): return self.name
class CourseGroup(TimeStampedModel):
    LEVELS=[("beginner","Beginner"),("elementary","Elementary"),("pre_intermediate","Pre-Intermediate"),
    ("intermediate","Intermediate"),("upper_intermediate","Upper-Intermediate"),("advanced","Advanced"),("ielts","IELTS")]
    name=models.CharField(max_length=100)
    level=models.CharField(max_length=25,choices=LEVELS)
    teacher=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.PROTECT,related_name="teaching_groups")
    students=models.ManyToManyField("students.StudentProfile",through="GroupMembership",related_name="groups")
    classroom=models.ForeignKey(Classroom,on_delete=models.SET_NULL,null=True,blank=True)
    days=models.CharField(max_length=100,help_text="Masalan: Mon,Wed,Fri")
    start_time=models.TimeField()
    end_time=models.TimeField()
    active=models.BooleanField(default=True)
    def __str__(self): return self.name
class GroupMembership(TimeStampedModel):
    group=models.ForeignKey(CourseGroup,on_delete=models.CASCADE)
    student=models.ForeignKey("students.StudentProfile",on_delete=models.CASCADE)
    joined_on=models.DateField(auto_now_add=True)
    active=models.BooleanField(default=True)
    class Meta: constraints=[models.UniqueConstraint(fields=["group","student"],name="unique_group_student")]
class Lesson(TimeStampedModel):
    group=models.ForeignKey(CourseGroup,on_delete=models.CASCADE,related_name="lessons")
    date=models.DateField()
    topic=models.CharField(max_length=200,blank=True)
    class Meta: constraints=[models.UniqueConstraint(fields=["group","date"],name="unique_group_lesson_date")]
