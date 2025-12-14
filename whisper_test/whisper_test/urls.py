"""
URL configuration for whisper_test project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from stt import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('upload/', views.upload_audio, name='upload_audio'),
    path('transcriptions/', views.transcription_list, name='transcription_list'),
    path('transcription/<int:pk>/', views.transcription_detail, name='transcription_detail'),
    path('api/transcribe/', views.api_transcribe, name='api_transcribe'),
]
