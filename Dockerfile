FROM python:3.12-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
RUN mkdir -p /data && useradd --system --uid 10001 --no-create-home studio && chown -R studio:studio /data /app
USER studio
RUN DJANGO_SECRET_KEY=build-only-not-a-runtime-secret-0000000000000000000000 python manage.py collectstatic --noinput
EXPOSE 8000
CMD ["sh","-c","python manage.py migrate --noinput && exec gunicorn studio.wsgi:application --bind 0.0.0.0:8000 --workers 1"]
