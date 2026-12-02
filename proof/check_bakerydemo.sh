#!/usr/bin/env bash
# wagtail/bakerydemo: install one planned stack and run it.
#  1. The stack (counted): a fresh site from this Wagtail's own `wagtail start` template, with the plan's other packages
#     wired in (django-storages, WhiteNoise, psycopg2 on PostgreSQL): checks, migrations, home page and admin login.
#  2. The 2021 app, unchanged (reported, not counted): bakerydemo's own code on the same stack, which shows where the
#     app's code must change. The plan flags those steps BREAKING (Wagtail 3.0 renamed its modules).
source "$(dirname "$0")/common.sh"
psql_db() { $py -c "import psycopg2; c = psycopg2.connect(host='$PGHOST', user='hello', password='hello', dbname='hello'); c.autocommit = True; c.cursor().execute('CREATE DATABASE $1')"; }

# 2 first, so its outcome lands in the result whatever 1 does
APP_OUTCOME=fail
out=$($py -m pip install -q --disable-pip-version-check $PINS django-dotenv dj-database-url django-cache-url wagtailfontawesome 2>&1)
if [ $? -ne 0 ]; then APP_DETAIL="install: $(echo "$out" | grep -m2 -iE 'error|because')"
else
  psql_db app
  (cd "$APP" && export DJANGO_SETTINGS_MODULE=bakerydemo.settings.production DJANGO_SECRET_KEY=ci-only \
     DATABASE_URL="postgres://hello:hello@$PGHOST:5432/app" CACHE_URL=locmem://
   # on failure, keep the exception line (the last line of the traceback)
   o=$($py manage.py check 2>&1) || { echo "check: $(echo "$o" | grep -v '^\s*$' | tail -1)"; exit 1; }
   o=$($py manage.py migrate --noinput 2>&1) || { echo "migrate: $(echo "$o" | grep -v '^\s*$' | tail -1)"; exit 1; }
   o=$($py manage.py collectstatic --noinput 2>&1) || { echo "collectstatic: $(echo "$o" | grep -v '^\s*$' | tail -1)"; exit 1; }
   o=$(get_pages /admin/login/) || { echo "GET /admin/login/: $o"; exit 1; }) > /tmp/app.log 2>&1
  if [ $? -eq 0 ]; then APP_OUTCOME=pass; APP_DETAIL="checks, migrations and the admin login page run unchanged"
  else APP_DETAIL="$(tail -2 /tmp/app.log)"; fi
fi
# the app's extra packages are not part of the plan: back to exactly the planned pins
new_venv $PINS >/dev/null 2>&1 || fail "reinstall: the planned pins alone"

# 1. The stack, in a fresh Wagtail site
mkdir -p /tmp/fresh && cd /tmp/fresh && /tmp/step-venv/bin/wagtail start proofsite >/dev/null 2>&1 || fail "wagtail start"
cd proofsite
cat >> proofsite/settings/base.py <<PY
import os
DATABASES = {"default": {"ENGINE": "django.db.backends.postgresql", "NAME": "hello", "USER": "hello",
                         "PASSWORD": "hello", "HOST": os.environ["PGHOST"], "PORT": "5432"}}
INSTALLED_APPS += ["storages"]
MIDDLEWARE.insert(1, "whitenoise.middleware.WhiteNoiseMiddleware")
PY
out=$($py manage.py check 2>&1) || fail "manage.py check: $(echo "$out" | tail -3)"
out=$($py manage.py migrate --noinput 2>&1) || fail "migrate: $(echo "$out" | tail -3)"
out=$(get_pages / /admin/login/) || fail "pages: $out"
passed "$($py -c "import django, wagtail, psycopg2, storages, whitenoise, sys; print(f'Python {sys.version.split()[0]}, Django {django.__version__}, Wagtail {wagtail.__version__}, psycopg2 {psycopg2.__version__.split()[0]}')")"
