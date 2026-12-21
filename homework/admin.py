from django.contrib import admin
from .models import Homework,HomeworkSubmission,HomeworkGrade
admin.site.register([Homework,HomeworkSubmission,HomeworkGrade])
