from django.shortcuts import render, redirect
from django.http import JsonResponse
from .forms import AudioUploadForm
from .models import AudioTranscription
from .services.whisper_service import WhisperTranscriber


def upload_audio(request):
    if request.method == 'POST':
        form = AudioUploadForm(request.POST, request.FILES)
        if form.is_valid():
            audio_transcription = form.save(commit=False)

            # Транскрибируем аудио
            result = WhisperTranscriber.transcribe_uploaded_file(
                request.FILES['audio_file'],
                model_size="small"  # Можно изменить на "small", "medium", "large"
            )

            if result:
                audio_transcription.transcription = result['text']
                audio_transcription.language = result['language']
                audio_transcription.processing_time = result['processing_time']
                audio_transcription.save()

                return render(request, 'transcription_result.html', {
                    'transcription': audio_transcription
                })
            else:
                form.add_error('audio_file', 'Ошибка при обработке аудио')

    else:
        form = AudioUploadForm()

    return render(request, 'upload_audio.html', {'form': form})


def transcription_list(request):
    transcriptions = AudioTranscription.objects.all().order_by('-created_at')
    return render(request, 'transcription_list.html', {'transcriptions': transcriptions})


def transcription_detail(request, pk):
    transcription = AudioTranscription.objects.get(pk=pk)
    return render(request, 'transcription_detail.html', {'transcription': transcription})


# API endpoint для AJAX запросов
def api_transcribe(request):
    if request.method == 'POST' and request.FILES.get('audio'):
        audio_file = request.FILES['audio']

        result = WhisperTranscriber.transcribe_uploaded_file(
            audio_file,
            model_size="base"
        )

        if result:
            return JsonResponse({
                'success': True,
                'transcription': result['text'],
                'language': result['language'],
                'processing_time': result['processing_time']
            })
        else:
            return JsonResponse({
                'success': False,
                'error': 'Ошибка при транскрибации'
            })

    return JsonResponse({'success': False, 'error': 'Неверный запрос'})