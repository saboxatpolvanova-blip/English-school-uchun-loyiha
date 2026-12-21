from django.db import models
from django.conf import settings
from core.models import TimeStampedModel
class Notification(TimeStampedModel):
    user=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name="notifications")
    title=models.CharField(max_length=200)
    message=models.TextField()
    read_at=models.DateTimeField(null=True,blank=True)
    kind=models.CharField(max_length=30,default="general")
