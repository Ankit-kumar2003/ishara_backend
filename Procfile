web: gunicorn core.wsgi --bind 0.0.0.0:$PORT --workers 2 --threads 4 --timeout 120
release: python manage.py migrate --noinput && python manage.py collectstatic --noinput
