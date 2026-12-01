#!/usr/bin/env bash
# Install one planned stack of testdrivenio/django-on-docker and run it: Django's system checks, migrations
# on a fresh database, and two pages served by gunicorn. Inputs (env): PY, PINS, EXPECT (pass|fail),
# DB (postgres|sqlite), APP (checkout of the app), OUT (result JSON).
set -uo pipefail
result() { printf '{"n":"%s","label":"%s","python":"%s","postgresql":"%s","pins":"%s","expect":"%s","outcome":"%s","detail":"%s"}\n' \
  "$N" "$LABEL" "$PY" "$PG" "$PINS" "$EXPECT" "$1" "$(echo "$2" | tr -d '"\\' | tr '\n' ' ' | cut -c1-300)" > "$OUT"; }
fail() { result fail "$1"; echo "FAIL: $1"; if [ "$EXPECT" = fail ]; then exit 0; else exit 1; fi; }

uv venv -q --python "$PY" /tmp/step-venv || fail "no Python $PY"
log=$(uv pip install -q --python /tmp/step-venv/bin/python $PINS 2>&1) || fail "install: $(echo "$log" | grep -m3 -iE 'error|because|requires' )"
cd "$APP/app"
export SECRET_KEY=ci-only DEBUG=0 DJANGO_ALLOWED_HOSTS="localhost 127.0.0.1"
if [ "${DB:-postgres}" = postgres ]; then
  export SQL_ENGINE=django.db.backends.postgresql SQL_DATABASE=hello SQL_USER=hello SQL_PASSWORD=hello SQL_HOST=localhost SQL_PORT=5432
fi
py=/tmp/step-venv/bin/python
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
versions=$($py -c "import django, gunicorn, psycopg2, sys; print(f'Python {sys.version.split()[0]}, Django {django.__version__}, gunicorn {gunicorn.__version__}, psycopg2 {psycopg2.__version__.split()[0]}')")
result pass "$versions"
echo "PASS: $versions"
if [ "$EXPECT" = fail ]; then echo "(expected to fail)"; exit 1; fi
