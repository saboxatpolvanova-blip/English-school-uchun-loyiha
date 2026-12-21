from django.db import models
from django.conf import settings
from core.models import TimeStampedModel
class StudentProfile(TimeStampedModel):
    STATUS=[("active","Active"),("paused","Paused"),("graduated","Graduated")]
    LEVELS=[("beginner","Beginner"),("elementary","Elementary"),("pre_intermediate","Pre-Intermediate"),
    ("intermediate","Intermediate"),("upper_intermediate","Upper-Intermediate"),("advanced","Advanced"),("ielts","IELTS")]
    user=models.OneToOneField(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name="student_profile")
    parent_phone=models.CharField(max_length=20,blank=True)
    birth_date=models.DateField(null=True,blank=True)
    photo=models.ImageField(upload_to="students/",blank=True)
    level=models.CharField(max_length=25,choices=LEVELS,default="beginner")
    monthly_fee=models.DecimalField(max_digits=10,decimal_places=2,default=0)
    status=models.CharField(max_length=15,choices=STATUS,default="active")
    notes=models.TextField(blank=True)
    def __str__(self): return self.user.get_full_name()
