from rest_framework import serializers
from .models import CourseGroup
class GroupSerializer(serializers.ModelSerializer):
    student_count=serializers.IntegerField(source="students.count",read_only=True)
    class Meta: model=CourseGroup; fields="__all__"
