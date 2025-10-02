# api/serializers.py

from rest_framework import serializers # type: ignore
from .models import Corporation, ComplaintRaiser, Complaint

class CorporationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Corporation
        fields = '__all__'
        extra_kwargs = {
            'corp_id': {'required': False}  # Optional in POST request
        }

class ComplaintRaiserSerializer(serializers.ModelSerializer):
    class Meta:
        model = ComplaintRaiser
        fields = '__all__'
        extra_kwargs = {
            'raiser_id': {'required': False}  # Optional in POST request
        }

class ComplaintSerializer(serializers.ModelSerializer):
    class Meta:
        model = Complaint
        fields = '__all__'
        extra_kwargs = {
            'complaint_id': {'required': False}  # Optional in POST request
        }
