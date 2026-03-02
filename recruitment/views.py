from django.shortcuts import render

from rest_framework.response import Response
from rest_framework.decorators import api_view
from .models import RecruitmentDrive
from .serializers import RecruitmentDriveSerializer

@api_view(['GET'])
def get_drives(request):
    drives = RecruitmentDrive.objects.all()
    serializer = RecruitmentDriveSerializer(drives, many=True)
    return Response(serializer.data)