from django.db import models
from django.core.files.storage import FileSystemStorage


class AudioTranscription(models.Model):
    audio_file = models.FileField(upload_to='audio_files/')
    transcription = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    language = models.CharField(max_length=10, blank=True)
    processing_time = models.FloatField(null=True, blank=True)

    def __str__(self):
        return f"Transcription {self.id}"