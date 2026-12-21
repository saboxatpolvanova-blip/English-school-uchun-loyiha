from rest_framework import serializers
from .models import Payment
class PaymentSerializer(serializers.ModelSerializer):
    class Meta: model=Payment; fields="__all__"; read_only_fields=["received_by"]
    def create(self,validated_data):
        validated_data["received_by"]=self.context["request"].user
        return super().create(validated_data)
