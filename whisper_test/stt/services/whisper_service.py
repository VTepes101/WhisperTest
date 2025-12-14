import whisper
import tempfile
import os
import time
from django.conf import settings


class WhisperTranscriber:
    _model = None

    @classmethod
    def get_model(cls, model_size="base"):
        """Получение или загрузка модели Whisper"""
        if cls._model is None:
            print(f"Загрузка модели Whisper ({model_size})...")
            cls._model = whisper.load_model(model_size)
            print("Модель загружена!")
        return cls._model

    @classmethod
    def transcribe_audio(cls, audio_path, model_size="base", language=None):
        """Транскрибация аудио файла"""
        try:
            model = cls.get_model(model_size)

            start_time = time.time()

            # Транскрибация
            result = model.transcribe(
                audio_path,
                language=language,
                fp16=False  # Используем CPU
            )

            processing_time = time.time() - start_time

            return {
                'text': result['text'],
                'language': result['language'],
                'processing_time': processing_time
            }

        except Exception as e:
            print(f"Ошибка при транскрибации: {e}")
            return None

    @classmethod
    def transcribe_uploaded_file(cls, uploaded_file, model_size="base", language=None):
        """Транскрибация загруженного файла"""
        try:
            # Создаем временный файл
            with tempfile.NamedTemporaryFile(delete=False, suffix='.tmp') as tmp_file:
                for chunk in uploaded_file.chunks():
                    tmp_file.write(chunk)
                tmp_path = tmp_file.name

            # Транскрибируем
            result = cls.transcribe_audio(tmp_path, model_size, language)

            # Удаляем временный файл
            os.unlink(tmp_path)

            return result

        except Exception as e:
            print(f"Ошибка при обработке файла: {e}")
            return None