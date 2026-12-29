#!/bin/sh
set -eu
python manage.py migrate --noinput
python manage.py collectstatic --noinput
exec gunicorn --config gunicorn-cfg.py core.wsgi:application
