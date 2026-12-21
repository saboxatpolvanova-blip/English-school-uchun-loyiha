from django.db import models
from django.conf import settings
from core.models import TimeStampedModel
class TeacherProfile(TimeStampedModel):
    user=models.OneToOneField(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name="teacher_profile")
    specialization=models.CharField(max_length=100,blank=True)
    hire_date=models.DateField(null=True,blank=True)
    active=models.BooleanField(default=True)
    def __str__(self): return self.user.get_full_name()
