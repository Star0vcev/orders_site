# Базовый образ
FROM python:3.12-slim

# Устанавливаем зависимости
ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

WORKDIR /app

COPY requirements.txt /app/
RUN pip install --upgrade pip
RUN pip install -r requirements.txt

COPY . /app/

# Создание папок для медиа
RUN mkdir -p /app/media

CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
