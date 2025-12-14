# Используем официальный Python образ
FROM python:3.11-slim

# Устанавливаем переменные окружения
ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

# Создаем рабочую директорию
WORKDIR /app

# Устанавливаем зависимости системы
RUN apt-get update && apt-get install -y \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# Создаем необходимые каталоги ПЕРЕД копированием кода
RUN mkdir -p /app/static \
    && mkdir -p /app/media \
    && mkdir -p /app/logs

# Копируем requirements.txt и устанавливаем зависимости Python
RUN pip install --upgrade pip
COPY requirements.txt .
RUN pip install -r requirements.txt

# Копируем проект
COPY . .

# Создаем пользователя для безопасности (опционально)
RUN useradd -m -r django-user && chown -R django-user /app
USER django-user

# Открываем порт
EXPOSE 8000

# Запускаем сервер
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]