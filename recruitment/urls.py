from django.urls import path
from .views import get_drives

urlpatterns = [
    path('drives/', get_drives),
]