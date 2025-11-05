# Dockerfile for Django IoT Sensor Management System
FROM python:3.11-slim

# Set environment variables
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_NO_CACHE_DIR=1

# Set work directory
WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    gcc \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements first for better caching
COPY requirements.txt .

# Install Python dependencies
RUN pip install --upgrade pip && \
    pip install -r requirements.txt

# Copy project files
COPY . .

# Create directory for Firebase credentials if needed
RUN mkdir -p persistence

# Run migrations and collect static files (optional)
RUN python manage.py collectstatic --noinput || true

# Expose port for Daphne server
EXPOSE 8000

# Default command - run Daphne ASGI server
CMD ["daphne", "-b", "0.0.0.0", "-p", "8000", "gestion_grandeurs.asgi:application"]
