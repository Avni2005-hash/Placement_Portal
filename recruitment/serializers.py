from rest_framework import serializers
from .models import RecruitmentDrive

class RecruitmentDriveSerializer(serializers.ModelSerializer):
    class Meta:
        model = RecruitmentDrive
        fields = '__all__'