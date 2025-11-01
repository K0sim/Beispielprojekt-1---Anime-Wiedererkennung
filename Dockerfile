FROM python:3.10-slim

## Umgebungsvariablen
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

## Arbeitsverzeichnis
WORKDIR /app

## Systemabhöngigkeiten installieren
RUN apt-get update && apt-get install -y \
    build-essential \
    curl \
    && rm -rf /var/lib/apt/lists/*

## Projektdateien in Container kopieren
COPY . .

## Python-Abhängigkeiten installieren
RUN pip install --no-cache-dir -e .

# PORTS
EXPOSE 8501

# Anwendung starten 
CMD ["streamlit", "run", "app/app.py", "--server.port=8501", "--server.address=0.0.0.0","--server.headless=true"]