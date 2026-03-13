# Use an official Python runtime as a parent image
FROM python:3.12-slim

# Set environment variables
ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

# Set work directory
WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    build-essential \
    libpq-dev \
    gettext \
    && rm -rf /var/lib/apt/lists/*

# Install Python dependencies
COPY requirements.txt /app/
RUN pip install --upgrade pip && pip install -r requirements.txt

# Copy project
COPY . /app/

# Create a shell script to run migrations and start the server
RUN echo '#!/bin/sh \n\
python manage.py migrate --noinput \n\
python manage.py collectstatic --noinput \n\
gunicorn config.wsgi:application --bind 0.0.0.0:8000 --workers 3' > /app/entrypoint.sh

RUN chmod +x /app/entrypoint.sh

# Specify the command to run on container start
CMD ["/app/entrypoint.sh"]
