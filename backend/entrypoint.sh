#!/usr/bin/env bash
set -e

if [ "$1" = 'worker' ]; then
  echo "Starting Celery worker"
  celery -A marketplace_app.celery_app worker --loglevel=info
  exit 0
fi

# Apply migrations (development convenience)
python manage.py migrate --noinput || true

# Collect static (if applicable)
# python manage.py collectstatic --noinput || true

# Start Gunicorn
gunicorn marketplace_app.wsgi:application -w 4 -b 0.0.0.0:8000
