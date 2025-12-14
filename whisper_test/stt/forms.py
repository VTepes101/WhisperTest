from django import forms
from .models import AudioTranscription

class AudioUploadForm(forms.ModelForm):
    class Meta:
        model = AudioTranscription
        fields = ['audio_file']
        widgets = {
            'audio_file': forms.FileInput(attrs={
                'accept': 'audio/*,video/*',
                'class': 'form-control'
            })
        }