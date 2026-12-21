from rest_framework import serializers
from .models import StudentProfile
class StudentSerializer(serializers.ModelSerializer):
    name=serializers.CharField(source="user.get_full_name",read_only=True)
    username=serializers.CharField(source="user.username",read_only=True)
    class Meta: model=StudentProfile; fields="__all__"
