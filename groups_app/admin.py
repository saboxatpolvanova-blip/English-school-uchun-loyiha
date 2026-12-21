from django.contrib import admin
from .models import CourseGroup,GroupMembership,Lesson,Classroom
admin.site.register([CourseGroup,GroupMembership,Lesson,Classroom])
