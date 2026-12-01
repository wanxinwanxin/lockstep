#!/usr/bin/env bash
# testdrivenio/django-on-docker: install one planned stack and run the app as it was in 2020: Django's system checks,
# migrations on a fresh database, and two pages served by gunicorn.
source "$(dirname "$0")/common.sh"
cd "$APP/app"
export SECRET_KEY=ci-only DEBUG=0 DJANGO_ALLOWED_HOSTS="localhost 127.0.0.1"
export SQL_ENGINE=django.db.backends.postgresql SQL_DATABASE=hello SQL_USER=hello SQL_PASSWORD=hello SQL_HOST="$PGHOST" SQL_PORT=5432
out=$($py manage.py check 2>&1) || fail "manage.py check: $(echo "$out" | tail -3)"
out=$($py manage.py migrate --noinput 2>&1) || fail "migrate: $(echo "$out" | tail -3)"
/tmp/step-venv/bin/gunicorn hello_django.wsgi:application --bind 127.0.0.1:8000 --workers 1 > /tmp/gunicorn.log 2>&1 &
gpid=$!
for _ in $(seq 30); do curl -s -o /dev/null http://127.0.0.1:8000/ && break; sleep 0.5; done
for path in / /admin/login/; do
  code=$(curl -s -o /dev/null -w '%{http_code}' "http://127.0.0.1:8000$path")
  [ "$code" = 200 ] || { kill $gpid; fail "GET $path returned $code: $(tail -3 /tmp/gunicorn.log)"; }
done
kill $gpid
passed "$($py -c "import django, gunicorn, psycopg2, sys; print(f'Python {sys.version.split()[0]}, Django {django.__version__}, gunicorn {gunicorn.__version__}, psycopg2 {psycopg2.__version__.split()[0]}')")"
