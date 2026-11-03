FROM python:3.13-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

#expects a scout_study/ folder to exist in your repository. We haven't created the actual app structure yet, so that's okay for now — we'll make sure it exists before we attempt to build or deploy.
COPY scout_study/ scout_study/

# Cloud Run tells the container which port to listen on via $PORT.
CMD exec gunicorn --bind :$PORT --workers 1 --threads 8 --timeout 0 scout_study:app
