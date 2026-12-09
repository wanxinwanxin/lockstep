# Plan proof: every planned stack, deployed and run

Workflow [`plan-proof.yml`](../.github/workflows/plan-proof.yml), re-run on every push that touches the planner or
data. Latest: https://github.com/wanxinwanxin/lockstep/actions/runs/48340764565, **71 of 71 planned stacks**:

| Repo | Planned stacks that deploy and run | What runs |
|---|---|---|
| [testdrivenio/django-on-docker@19554beaf1](https://github.com/testdrivenio/django-on-docker/tree/19554beaf1) (2020) | **13 of 13** | the 2020 app's own code: checks, migrations, two pages |
| [wagtail/bakerydemo@7803f451d2](https://github.com/wagtail/bakerydemo/tree/7803f451d2) (2021) | **39 of 39** | a fresh site from each Wagtail's own template, with the plan's pins; the 2021 app's own code, run separately and not counted, breaks at 3 steps (flagged BREAKING) |
| [MLH/mlh-hackathon-flask-starter@94ce6a8fb7](https://github.com/MLH/mlh-hackathon-flask-starter/tree/94ce6a8fb7) (2019) | **12 of 12** | the app's own code: its home page through Flask's test client |
| [greyli/albumy@dfb591fd50](https://github.com/greyli/albumy/tree/dfb591fd50) (2021) | **7 of 7** | the app's own code: `create_app('testing')`, its tables, three pages; planned through `lockstep verify`, so its pins carry what verify found by installing |

Earlier runs, what each found and what changed (psycopg2 2.9 with Django 3.0, misaka's cffi, pathtools on Python 3.12),
and the "naive" end-state job dropped on Dec 3 (it kept the old Python): [history](#history) below and
[docs/history.md](../docs/history.md).

Each stack runs in its own CI job, in the official `python:<version>` image the repo deployed on, with a
`postgres:<version>` service, and installs exactly the planned pins (each release line's newest patch).

- **django-on-docker:** the 2020 app itself: `manage.py check`, `migrate` on a fresh database, then `/` and
  `/admin/login/` through gunicorn must answer 200.
- **bakerydemo:** a fresh site from that Wagtail's own `wagtail start` template, with the plan's other packages wired in
  (django-storages, WhiteNoise, psycopg2 on PostgreSQL): checks, migrations, home page and admin login. This tests what
  the plan claims, that the packages work together. Separately, and not counted, the 2021 app's own code runs unchanged
  on the same stack, to see where the app's code must change.

What the proof can't show: migrating production data between PostgreSQL versions, or the apps' own test suites
(django-on-docker has none; bakerydemo's code needs the changes below first).

Before the deploys, the same workflow has Relate prove every saved step of the six example plans
(`lockstep prove <stack>`: one Cypher query per step checks every `REQUIRES` edge between the step's releases against a
`COMPATIBLE_WITH` edge, [the query](../docs/cypher.md#prove-a-plan)): 1,111 requirement edges over 90 steps, none unmet
([run 48340764565](https://github.com/wanxinwanxin/lockstep/actions/runs/48340764565)).

## What the runs found

1. **psycopg2 2.9 breaks Django 3.0.** The first run
   ([46763491955](https://github.com/wanxinwanxin/lockstep/actions/runs/46763491955)) deployed 12 of 13
   django-on-docker stacks: with psycopg2 2.9 and Django 3.0, `migrate` failed with *"database connection isn't set to
   UTC"*. Neither package declares it ([Django #32856](https://code.djangoproject.com/ticket/32856)). It is now a
   curated fact, and the plan moves Django to 3.1 first.
2. **Where bakerydemo's own code must change.** Unchanged, the 2021 app runs on steps 0–13, then breaks at Django 4.0
   (`django.conf.urls.url` removed), at Wagtail 5.0 (`wagtail.core` removed) and at Wagtail 6.0 (ModelAdmin removed).
   The packages work together at every step (39 of 39): these are API removals in the app's code. Each is now in
   [`breaking.yml`](../data/curated/breaking.yml), so the plan flags those steps BREAKING, with the release notes.

Every planned stack of the latest run, [48340764565](https://github.com/wanxinwanxin/lockstep/actions/runs/48340764565), made from its artifacts with [`proof/summary.py`](summary.py).

## Details: albumy

**7 of 7 planned stacks deploy and run.**

| # | stack | Python | PostgreSQL | pins | expected | outcome |
|---|---|---|---|---|---|---|
| 0 | start | 3.8 | 12 | `blinker==1.4 bootstrap-flask==1.2.0 click==7.1.1 faker==4.0.2 flask-avatars==0.2.2 flask-dropzone==1.5.4 flask-login==0.5.0 flask-mail==0.9.1 flask-moment==0.9.0 flask-sqlalchemy==2.4.1 flask-whooshee==0.7.0 flask-wtf==0.14.3 flask==1.1.2 itsdangerous==1.1.0 jinja2==2.11.1 markupsafe==1.1.1 pathtools==0.1.2 pillow==7.1.1 python-dateutil==2.8.1 python-dotenv==0.12.0 six==1.14.0 sqlalchemy==1.3.15 text-unidecode==1.3 watchdog==0.10.2 werkzeug==1.0.1 whoosh==2.7.4 wtforms==2.2.1` | pass | ✅ pass: Python 3.8.20, Flask 1.1.2, Werkzeug 1.0.1, Jinja2 2.11.1, Flask-Login 0.5.0  |
| 1 | step 1: Flask-Login 0.5 → 0.6, Flask-Mail 0.9 → 0.10, Flask-SQLAlchemy 2.4 → 2.5, Flask-WTF 0.14.3 → 1.2.1, Pillow 7.1 → 9.5 | 3.8 | 12 | `blinker==1.4 bootstrap-flask==1.2.0 click==7.1.1 faker==4.0.2 flask-avatars==0.2.2 flask-dropzone==1.5.4 flask-login==0.6.3 flask-mail==0.10.0 flask-moment==0.9.0 flask-sqlalchemy==2.5.1 flask-whooshee==0.7.0 flask-wtf==1.2.1 flask==1.1.2 itsdangerous==1.1.0 jinja2==2.11.1 markupsafe==1.1.1 pathtools==0.1.2 pillow==9.5.0 python-dateutil==2.8.1 python-dotenv==0.12.0 six==1.14.0 sqlalchemy==1.3.15 text-unidecode==1.3 watchdog==0.10.2 werkzeug==1.0.1 whoosh==2.7.4 wtforms==2.2.1` | pass | ✅ pass: Python 3.8.20, Flask 1.1.2, Werkzeug 1.0.1, Jinja2 2.11.1, Flask-Login 0.6.3  |
| 2 | step 2: python-dateutil 2.8 → 2.9, python-dotenv 0.12 → 1.0, six 1.14 → 1.17 | 3.8 | 12 | `blinker==1.4 bootstrap-flask==1.2.0 click==7.1.1 faker==4.0.2 flask-avatars==0.2.2 flask-dropzone==1.5.4 flask-login==0.6.3 flask-mail==0.10.0 flask-moment==0.9.0 flask-sqlalchemy==2.5.1 flask-whooshee==0.7.0 flask-wtf==1.2.1 flask==1.1.2 itsdangerous==1.1.0 jinja2==2.11.1 markupsafe==1.1.1 pathtools==0.1.2 pillow==9.5.0 python-dateutil==2.9.0.post0 python-dotenv==1.0.1 six==1.17.0 sqlalchemy==1.3.15 text-unidecode==1.3 watchdog==0.10.2 werkzeug==1.0.1 whoosh==2.7.4 wtforms==2.2.1` | pass | ✅ pass: Python 3.8.20, Flask 1.1.2, Werkzeug 1.0.1, Jinja2 2.11.1, Flask-Login 0.6.3  |
| 3 | step 3: SQLAlchemy 1.3.15 → 1.4 | 3.8 | 12 | `blinker==1.4 bootstrap-flask==1.2.0 click==7.1.1 faker==4.0.2 flask-avatars==0.2.2 flask-dropzone==1.5.4 flask-login==0.6.3 flask-mail==0.10.0 flask-moment==0.9.0 flask-sqlalchemy==2.5.1 flask-whooshee==0.7.0 flask-wtf==1.2.1 flask==1.1.2 itsdangerous==1.1.0 jinja2==2.11.1 markupsafe==1.1.1 pathtools==0.1.2 pillow==9.5.0 python-dateutil==2.9.0.post0 python-dotenv==1.0.1 six==1.17.0 sqlalchemy==1.4.54 text-unidecode==1.3 watchdog==0.10.2 werkzeug==1.0.1 whoosh==2.7.4 wtforms==2.2.1` | pass | ✅ pass: Python 3.8.20, Flask 1.1.2, Werkzeug 1.0.1, Jinja2 2.11.1, Flask-Login 0.6.3  |
| 4 | step 4: Flask 1.1 → 2.2 — in lockstep with click 7.1 → 8.0, itsdangerous 1.1 → 2.0, Jinja2 2.11 → 3.0, Werkzeug 1.0 → 2.2, Flask-SQLAlchemy 2.5 → 3.0, MarkupSafe 1.1 → 2.1 | 3.8 | 12 | `blinker==1.4 bootstrap-flask==1.2.0 click==8.0.4 faker==4.0.2 flask-avatars==0.2.2 flask-dropzone==1.5.4 flask-login==0.6.3 flask-mail==0.10.0 flask-moment==0.9.0 flask-sqlalchemy==3.0.5 flask-whooshee==0.7.0 flask-wtf==1.2.1 flask==2.2.5 itsdangerous==2.0.1 jinja2==3.0.3 markupsafe==2.1.5 pathtools==0.1.2 pillow==9.5.0 python-dateutil==2.9.0.post0 python-dotenv==1.0.1 six==1.17.0 sqlalchemy==1.4.54 text-unidecode==1.3 watchdog==0.10.2 werkzeug==2.2.3 whoosh==2.7.4 wtforms==2.2.1` | pass | ✅ pass: Python 3.8.20, Flask 2.2.5, Werkzeug 2.2.3, Jinja2 3.0.3, Flask-Login 0.6.3  |
| 5 | step 5: Pillow 9.5 → 10.4 | 3.8 | 12 | `blinker==1.4 bootstrap-flask==1.2.0 click==8.0.4 faker==4.0.2 flask-avatars==0.2.2 flask-dropzone==1.5.4 flask-login==0.6.3 flask-mail==0.10.0 flask-moment==0.9.0 flask-sqlalchemy==3.0.5 flask-whooshee==0.7.0 flask-wtf==1.2.1 flask==2.2.5 itsdangerous==2.0.1 jinja2==3.0.3 markupsafe==2.1.5 pathtools==0.1.2 pillow==10.4.0 python-dateutil==2.9.0.post0 python-dotenv==1.0.1 six==1.17.0 sqlalchemy==1.4.54 text-unidecode==1.3 watchdog==0.10.2 werkzeug==2.2.3 whoosh==2.7.4 wtforms==2.2.1` | pass | ✅ pass: Python 3.8.20, Flask 2.2.5, Werkzeug 2.2.3, Jinja2 3.0.3, Flask-Login 0.6.3  |
| 6 | step 6: Python 3.8 → 3.12 | 3.12 | 12 | `blinker==1.4 bootstrap-flask==1.2.0 click==8.0.4 faker==4.0.2 flask-avatars==0.2.2 flask-dropzone==1.5.4 flask-login==0.6.3 flask-mail==0.10.0 flask-moment==1.0.6 flask-sqlalchemy==3.0.5 flask-whooshee==0.7.0 flask-wtf==1.2.1 flask==2.2.5 itsdangerous==2.0.1 jinja2==3.0.3 markupsafe==2.1.5 pillow==10.4.0 python-dateutil==2.9.0.post0 python-dotenv==1.0.1 six==1.17.0 sqlalchemy==1.4.54 text-unidecode==1.3 watchdog==7.1.1 werkzeug==2.2.3 whoosh==2.7.4 wtforms==2.2.1` | pass | ✅ pass: Python 3.12.16, Flask 2.2.5, Werkzeug 2.2.3, Jinja2 3.0.3, Flask-Login 0.6.3  |

## Details: bakerydemo-2021

**39 of 39 planned stacks deploy and run.**

The 2021 app's own code, unchanged, runs on 14 of 39; first failure at step 14: Django 3.2 → 4.0: check: ImportError: cannot import name 'url' from 'django.conf.urls' (/tmp/step-venv/lib/python3.8/site-packages/django/conf/urls/__init__.py) .

| # | stack | Python | PostgreSQL | pins | expected | outcome | app unchanged |
|---|---|---|---|---|---|---|---|
| 0 | start | 3.7 | 9.6 | `django-storages==1.8 django==3.1.14 psycopg2==2.7.7 wagtail==2.13.5 whitenoise==5.0.1` | pass | ✅ pass: Python 3.7.17, Django 3.1.14, Wagtail 2.13.5, psycopg2 2.7.7  | pass checks, migrations and the admin login page run unchanged  |
| 1 | step 1: psycopg2 (source build) 2.7.7 → 2.9.9 | 3.7 | 9.6 | `django-storages==1.8 django==3.1.14 psycopg2==2.9.9 wagtail==2.13.5 whitenoise==5.0.1` | pass | ✅ pass: Python 3.7.17, Django 3.1.14, Wagtail 2.13.5, psycopg2 2.9.9  | pass checks, migrations and the admin login page run unchanged  |
| 2 | step 2: Wagtail 2.13 → 2.14 | 3.7 | 9.6 | `django-storages==1.8 django==3.1.14 psycopg2==2.9.9 wagtail==2.14.2 whitenoise==5.0.1` | pass | ✅ pass: Python 3.7.17, Django 3.1.14, Wagtail 2.14.2, psycopg2 2.9.9  | pass checks, migrations and the admin login page run unchanged  |
| 3 | step 3: Wagtail 2.14 → 2.15 | 3.7 | 9.6 | `django-storages==1.8 django==3.1.14 psycopg2==2.9.9 wagtail==2.15.6 whitenoise==5.0.1` | pass | ✅ pass: Python 3.7.17, Django 3.1.14, Wagtail 2.15.6, psycopg2 2.9.9  | pass checks, migrations and the admin login page run unchanged  |
| 4 | step 4: django-storages 1.8 → 1.12, WhiteNoise 5.0 → 6.0 | 3.7 | 9.6 | `django-storages==1.12.3 django==3.1.14 psycopg2==2.9.9 wagtail==2.15.6 whitenoise==6.0.0` | pass | ✅ pass: Python 3.7.17, Django 3.1.14, Wagtail 2.15.6, psycopg2 2.9.9  | pass checks, migrations and the admin login page run unchanged  |
| 5 | step 5: Django 3.1 → 3.2 | 3.7 | 9.6 | `django-storages==1.12.3 django==3.2.25 psycopg2==2.9.9 wagtail==2.15.6 whitenoise==6.0.0` | pass | ✅ pass: Python 3.7.17, Django 3.2.25, Wagtail 2.15.6, psycopg2 2.9.9  | pass checks, migrations and the admin login page run unchanged  |
| 6 | step 6: Wagtail 2.15 → 2.16 | 3.7 | 9.6 | `django-storages==1.12.3 django==3.2.25 psycopg2==2.9.9 wagtail==2.16.3 whitenoise==6.0.0` | pass | ✅ pass: Python 3.7.17, Django 3.2.25, Wagtail 2.16.3, psycopg2 2.9.9  | pass checks, migrations and the admin login page run unchanged  |
| 7 | step 7: Wagtail 2.16 → 3.0 | 3.7 | 9.6 | `django-storages==1.12.3 django==3.2.25 psycopg2==2.9.9 wagtail==3.0.3 whitenoise==6.0.0` | pass | ✅ pass: Python 3.7.17, Django 3.2.25, Wagtail 3.0.3, psycopg2 2.9.9  | pass checks, migrations and the admin login page run unchanged  |
| 8 | step 8: Wagtail 3.0 → 4.0 | 3.7 | 9.6 | `django-storages==1.12.3 django==3.2.25 psycopg2==2.9.9 wagtail==4.0.4 whitenoise==6.0.0` | pass | ✅ pass: Python 3.7.17, Django 3.2.25, Wagtail 4.0.4, psycopg2 2.9.9  | pass checks, migrations and the admin login page run unchanged  |
| 9 | step 9: Wagtail 4.0 → 4.1 | 3.7 | 9.6 | `django-storages==1.12.3 django==3.2.25 psycopg2==2.9.9 wagtail==4.1.9 whitenoise==6.0.0` | pass | ✅ pass: Python 3.7.17, Django 3.2.25, Wagtail 4.1.9, psycopg2 2.9.9  | pass checks, migrations and the admin login page run unchanged  |
| 10 | step 10: Wagtail 4.1 → 4.2 | 3.7 | 9.6 | `django-storages==1.12.3 django==3.2.25 psycopg2==2.9.9 wagtail==4.2.4 whitenoise==6.0.0` | pass | ✅ pass: Python 3.7.17, Django 3.2.25, Wagtail 4.2.4, psycopg2 2.9.9  | pass checks, migrations and the admin login page run unchanged  |
| 11 | step 11: django-storages 1.12 → 1.13 | 3.7 | 9.6 | `django-storages==1.13.2 django==3.2.25 psycopg2==2.9.9 wagtail==4.2.4 whitenoise==6.0.0` | pass | ✅ pass: Python 3.7.17, Django 3.2.25, Wagtail 4.2.4, psycopg2 2.9.9  | pass checks, migrations and the admin login page run unchanged  |
| 12 | step 12: PostgreSQL 9.6 → 10 | 3.7 | 10 | `django-storages==1.13.2 django==3.2.25 psycopg2==2.9.9 wagtail==4.2.4 whitenoise==6.0.0` | pass | ✅ pass: Python 3.7.17, Django 3.2.25, Wagtail 4.2.4, psycopg2 2.9.9  | pass checks, migrations and the admin login page run unchanged  |
| 13 | step 13: Python 3.7 → 3.8 | 3.8 | 10 | `django-storages==1.13.2 django==3.2.25 psycopg2==2.9.9 wagtail==4.2.4 whitenoise==6.0.0` | pass | ✅ pass: Python 3.8.20, Django 3.2.25, Wagtail 4.2.4, psycopg2 2.9.9  | pass checks, migrations and the admin login page run unchanged  |
| 14 | step 14: Django 3.2 → 4.0 | 3.8 | 10 | `django-storages==1.13.2 django==4.0.10 psycopg2==2.9.9 wagtail==4.2.4 whitenoise==6.0.0` | pass | ✅ pass: Python 3.8.20, Django 4.0.10, Wagtail 4.2.4, psycopg2 2.9.9  | fail check: ImportError: cannot import name 'url' from 'django.conf.urls' (/tmp/step-venv/lib/python3.8/s |
| 15 | step 15: WhiteNoise 6.0 → 6.7 | 3.8 | 10 | `django-storages==1.13.2 django==4.0.10 psycopg2==2.9.9 wagtail==4.2.4 whitenoise==6.7.0` | pass | ✅ pass: Python 3.8.20, Django 4.0.10, Wagtail 4.2.4, psycopg2 2.9.9  | fail check: ImportError: cannot import name 'url' from 'django.conf.urls' (/tmp/step-venv/lib/python3.8/s |
| 16 | step 16: PostgreSQL 10 → 11 | 3.8 | 11 | `django-storages==1.13.2 django==4.0.10 psycopg2==2.9.9 wagtail==4.2.4 whitenoise==6.7.0` | pass | ✅ pass: Python 3.8.20, Django 4.0.10, Wagtail 4.2.4, psycopg2 2.9.9  | fail check: ImportError: cannot import name 'url' from 'django.conf.urls' (/tmp/step-venv/lib/python3.8/s |
| 17 | step 17: Django 4.0 → 4.1 | 3.8 | 11 | `django-storages==1.13.2 django==4.1.13 psycopg2==2.9.9 wagtail==4.2.4 whitenoise==6.7.0` | pass | ✅ pass: Python 3.8.20, Django 4.1.13, Wagtail 4.2.4, psycopg2 2.9.9  | fail check: ImportError: cannot import name 'url' from 'django.conf.urls' (/tmp/step-venv/lib/python3.8/s |
| 18 | step 18: django-storages 1.13 → 1.14 | 3.8 | 11 | `django-storages==1.14.6 django==4.1.13 psycopg2==2.9.9 wagtail==4.2.4 whitenoise==6.7.0` | pass | ✅ pass: Python 3.8.20, Django 4.1.13, Wagtail 4.2.4, psycopg2 2.9.9  | fail check: ImportError: cannot import name 'url' from 'django.conf.urls' (/tmp/step-venv/lib/python3.8/s |
| 19 | step 19: Wagtail 4.2 → 5.0 | 3.8 | 11 | `django-storages==1.14.6 django==4.1.13 psycopg2==2.9.9 wagtail==5.0.5 whitenoise==6.7.0` | pass | ✅ pass: Python 3.8.20, Django 4.1.13, Wagtail 5.0.5, psycopg2 2.9.9  | fail check: ModuleNotFoundError: No module named 'wagtail.core'  |
| 20 | step 20: Wagtail 5.0 → 5.1 | 3.8 | 11 | `django-storages==1.14.6 django==4.1.13 psycopg2==2.9.9 wagtail==5.1.3 whitenoise==6.7.0` | pass | ✅ pass: Python 3.8.20, Django 4.1.13, Wagtail 5.1.3, psycopg2 2.9.9  | fail check: ModuleNotFoundError: No module named 'wagtail.core'  |
| 21 | step 21: Wagtail 5.1 → 5.2 | 3.8 | 11 | `django-storages==1.14.6 django==4.1.13 psycopg2==2.9.9 wagtail==5.2.8 whitenoise==6.7.0` | pass | ✅ pass: Python 3.8.20, Django 4.1.13, Wagtail 5.2.8, psycopg2 2.9.9  | fail check: ModuleNotFoundError: No module named 'wagtail.core'  |
| 22 | step 22: PostgreSQL 11 → 16 | 3.8 | 16 | `django-storages==1.14.6 django==4.1.13 psycopg2==2.9.9 wagtail==5.2.8 whitenoise==6.7.0` | pass | ✅ pass: Python 3.8.20, Django 4.1.13, Wagtail 5.2.8, psycopg2 2.9.9  | fail check: ModuleNotFoundError: No module named 'wagtail.core'  |
| 23 | step 23: Django 4.1 → 4.2 | 3.8 | 16 | `django-storages==1.14.6 django==4.2.30 psycopg2==2.9.9 wagtail==5.2.8 whitenoise==6.7.0` | pass | ✅ pass: Python 3.8.20, Django 4.2.30, Wagtail 5.2.8, psycopg2 2.9.9  | fail check: TypeError: 'type' object is not subscriptable  |
| 24 | step 24: Wagtail 5.2 → 6.0 | 3.8 | 16 | `django-storages==1.14.6 django==4.2.30 psycopg2==2.9.9 wagtail==6.0.6 whitenoise==6.7.0` | pass | ✅ pass: Python 3.8.20, Django 4.2.30, Wagtail 6.0.6, psycopg2 2.9.9  | fail check: TypeError: 'type' object is not subscriptable  |
| 25 | step 25: Wagtail 6.0 → 6.1 | 3.8 | 16 | `django-storages==1.14.6 django==4.2.30 psycopg2==2.9.9 wagtail==6.1.3 whitenoise==6.7.0` | pass | ✅ pass: Python 3.8.20, Django 4.2.30, Wagtail 6.1.3, psycopg2 2.9.9  | fail check: TypeError: 'type' object is not subscriptable  |
| 26 | step 26: Wagtail 6.1 → 6.2 | 3.8 | 16 | `django-storages==1.14.6 django==4.2.30 psycopg2==2.9.9 wagtail==6.2.4 whitenoise==6.7.0` | pass | ✅ pass: Python 3.8.20, Django 4.2.30, Wagtail 6.2.4, psycopg2 2.9.9  | fail check: TypeError: 'type' object is not subscriptable  |
| 27 | step 27: Python 3.8 → 3.12 | 3.12 | 16 | `django-storages==1.14.6 django==4.2.30 psycopg2==2.9.9 wagtail==6.2.4 whitenoise==6.7.0` | pass | ✅ pass: Python 3.12.16, Django 4.2.30, Wagtail 6.2.4, psycopg2 2.9.9  | fail check: ModuleNotFoundError: No module named 'wagtail.contrib.modeladmin'  |
| 28 | step 28: WhiteNoise 6.7 → 6.12 | 3.12 | 16 | `django-storages==1.14.6 django==4.2.30 psycopg2==2.9.9 wagtail==6.2.4 whitenoise==6.12.0` | pass | ✅ pass: Python 3.12.16, Django 4.2.30, Wagtail 6.2.4, psycopg2 2.9.9  | fail check: ModuleNotFoundError: No module named 'wagtail.contrib.modeladmin'  |
| 29 | step 29: Django 4.2 → 5.0 | 3.12 | 16 | `django-storages==1.14.6 django==5.0.14 psycopg2==2.9.9 wagtail==6.2.4 whitenoise==6.12.0` | pass | ✅ pass: Python 3.12.16, Django 5.0.14, Wagtail 6.2.4, psycopg2 2.9.9  | fail check: ModuleNotFoundError: No module named 'wagtail.contrib.modeladmin'  |
| 30 | step 30: Wagtail 6.2 → 6.3 | 3.12 | 16 | `django-storages==1.14.6 django==5.0.14 psycopg2==2.9.9 wagtail==6.3.8 whitenoise==6.12.0` | pass | ✅ pass: Python 3.12.16, Django 5.0.14, Wagtail 6.3.8, psycopg2 2.9.9  | fail check: ModuleNotFoundError: No module named 'wagtail.contrib.modeladmin'  |
| 31 | step 31: Django 5.0 → 5.1 | 3.12 | 16 | `django-storages==1.14.6 django==5.1.15 psycopg2==2.9.9 wagtail==6.3.8 whitenoise==6.12.0` | pass | ✅ pass: Python 3.12.16, Django 5.1.15, Wagtail 6.3.8, psycopg2 2.9.9  | fail check: ModuleNotFoundError: No module named 'wagtail.contrib.modeladmin'  |
| 32 | step 32: Wagtail 6.3 → 6.4 | 3.12 | 16 | `django-storages==1.14.6 django==5.1.15 psycopg2==2.9.9 wagtail==6.4.2 whitenoise==6.12.0` | pass | ✅ pass: Python 3.12.16, Django 5.1.15, Wagtail 6.4.2, psycopg2 2.9.9  | fail check: ModuleNotFoundError: No module named 'wagtail.contrib.modeladmin'  |
| 33 | step 33: Wagtail 6.4 → 7.0 | 3.12 | 16 | `django-storages==1.14.6 django==5.1.15 psycopg2==2.9.9 wagtail==7.0.10 whitenoise==6.12.0` | pass | ✅ pass: Python 3.12.16, Django 5.1.15, Wagtail 7.0.10, psycopg2 2.9.9  | fail check: ModuleNotFoundError: No module named 'wagtail.contrib.modeladmin'  |
| 34 | step 34: Django 5.1 → 5.2 | 3.12 | 16 | `django-storages==1.14.6 django==5.2.19 psycopg2==2.9.9 wagtail==7.0.10 whitenoise==6.12.0` | pass | ✅ pass: Python 3.12.16, Django 5.2.19, Wagtail 7.0.10, psycopg2 2.9.9  | fail check: ModuleNotFoundError: No module named 'wagtail.contrib.modeladmin'  |
| 35 | step 35: Wagtail 7.0 → 7.1 | 3.12 | 16 | `django-storages==1.14.6 django==5.2.19 psycopg2==2.9.9 wagtail==7.1.3 whitenoise==6.12.0` | pass | ✅ pass: Python 3.12.16, Django 5.2.19, Wagtail 7.1.3, psycopg2 2.9.9  | fail check: ModuleNotFoundError: No module named 'wagtail.contrib.modeladmin'  |
| 36 | step 36: Wagtail 7.1 → 7.2 | 3.12 | 16 | `django-storages==1.14.6 django==5.2.19 psycopg2==2.9.9 wagtail==7.2.3 whitenoise==6.12.0` | pass | ✅ pass: Python 3.12.16, Django 5.2.19, Wagtail 7.2.3, psycopg2 2.9.9  | fail check: ModuleNotFoundError: No module named 'wagtail.contrib.modeladmin'  |
| 37 | step 37: Wagtail 7.2 → 7.3 | 3.12 | 16 | `django-storages==1.14.6 django==5.2.19 psycopg2==2.9.9 wagtail==7.3.4 whitenoise==6.12.0` | pass | ✅ pass: Python 3.12.16, Django 5.2.19, Wagtail 7.3.4, psycopg2 2.9.9  | fail check: ModuleNotFoundError: No module named 'wagtail.contrib.modeladmin'  |
| 38 | step 38: Wagtail 7.3 → 7.4 | 3.12 | 16 | `django-storages==1.14.6 django==5.2.19 psycopg2==2.9.9 wagtail==7.4.4 whitenoise==6.12.0` | pass | ✅ pass: Python 3.12.16, Django 5.2.19, Wagtail 7.4.4, psycopg2 2.9.9  | fail check: ModuleNotFoundError: No module named 'wagtail.contrib.modeladmin'  |

## Details: django-on-docker-2020

**13 of 13 planned stacks deploy and run.**

| # | stack | Python | PostgreSQL | pins | expected | outcome |
|---|---|---|---|---|---|---|
| 0 | start | 3.8 | 12 | `django==3.0.14 gunicorn==20.0.4 psycopg2-binary==2.8.6` | pass | ✅ pass: Python 3.8.20, Django 3.0.14, gunicorn 20.0.4, psycopg2 2.8.6  |
| 1 | step 1: Gunicorn 20.0.4 → 23.0 | 3.8 | 12 | `django==3.0.14 gunicorn==23.0.0 psycopg2-binary==2.8.6` | pass | ✅ pass: Python 3.8.20, Django 3.0.14, gunicorn 23.0.0, psycopg2 2.8.6  |
| 2 | step 2: Django 3.0 → 3.1 | 3.8 | 12 | `django==3.1.14 gunicorn==23.0.0 psycopg2-binary==2.8.6` | pass | ✅ pass: Python 3.8.20, Django 3.1.14, gunicorn 23.0.0, psycopg2 2.8.6  |
| 3 | step 3: psycopg2-binary 2.8.5 → 2.9.10 | 3.8 | 12 | `django==3.1.14 gunicorn==23.0.0 psycopg2-binary==2.9.10` | pass | ✅ pass: Python 3.8.20, Django 3.1.14, gunicorn 23.0.0, psycopg2 2.9.10  |
| 4 | step 4: Django 3.1 → 3.2 | 3.8 | 12 | `django==3.2.25 gunicorn==23.0.0 psycopg2-binary==2.9.10` | pass | ✅ pass: Python 3.8.20, Django 3.2.25, gunicorn 23.0.0, psycopg2 2.9.10  |
| 5 | step 5: Django 3.2 → 4.0 | 3.8 | 12 | `django==4.0.10 gunicorn==23.0.0 psycopg2-binary==2.9.10` | pass | ✅ pass: Python 3.8.20, Django 4.0.10, gunicorn 23.0.0, psycopg2 2.9.10  |
| 6 | step 6: Django 4.0 → 4.1 | 3.8 | 12 | `django==4.1.13 gunicorn==23.0.0 psycopg2-binary==2.9.10` | pass | ✅ pass: Python 3.8.20, Django 4.1.13, gunicorn 23.0.0, psycopg2 2.9.10  |
| 7 | step 7: Django 4.1 → 4.2 | 3.8 | 12 | `django==4.2.30 gunicorn==23.0.0 psycopg2-binary==2.9.10` | pass | ✅ pass: Python 3.8.20, Django 4.2.30, gunicorn 23.0.0, psycopg2 2.9.10  |
| 8 | step 8: Python 3.8 → 3.12 | 3.12 | 12 | `django==4.2.30 gunicorn==23.0.0 psycopg2-binary==2.9.10` | pass | ✅ pass: Python 3.12.16, Django 4.2.30, gunicorn 23.0.0, psycopg2 2.9.10  |
| 9 | step 9: Django 4.2 → 5.0 | 3.12 | 12 | `django==5.0.14 gunicorn==23.0.0 psycopg2-binary==2.9.10` | pass | ✅ pass: Python 3.12.16, Django 5.0.14, gunicorn 23.0.0, psycopg2 2.9.10  |
| 10 | step 10: PostgreSQL 12 → 16 | 3.12 | 16 | `django==5.0.14 gunicorn==23.0.0 psycopg2-binary==2.9.10` | pass | ✅ pass: Python 3.12.16, Django 5.0.14, gunicorn 23.0.0, psycopg2 2.9.10  |
| 11 | step 11: Django 5.0 → 5.1 | 3.12 | 16 | `django==5.1.15 gunicorn==23.0.0 psycopg2-binary==2.9.10` | pass | ✅ pass: Python 3.12.16, Django 5.1.15, gunicorn 23.0.0, psycopg2 2.9.10  |
| 12 | step 12: Django 5.1 → 5.2 | 3.12 | 16 | `django==5.2.19 gunicorn==23.0.0 psycopg2-binary==2.9.10` | pass | ✅ pass: Python 3.12.16, Django 5.2.19, gunicorn 23.0.0, psycopg2 2.9.10  |

## Details: mlh-flask-starter

**12 of 12 planned stacks deploy and run.**

| # | stack | Python | PostgreSQL | pins | expected | outcome |
|---|---|---|---|---|---|---|
| 0 | start | 3.6 | 12 | `alembic==1.0.6 certifi==2018.11.29 cffi==1.11.5 chardet==3.0.4 click==7.0 flask-misaka==1.0.0 flask-sqlalchemy==2.3.2 flask==1.0.2 gunicorn==19.9.0 idna==2.8 itsdangerous==1.1.0 jinja2==2.10.1 mako==1.0.7 markupsafe==1.1.0 misaka==2.1.1 psycopg2==2.7.3.2 pycparser==2.19 python-dotenv==0.10.1 python-editor==1.0.3 requests==2.21.0 six==1.12.0 sqlalchemy==1.3.0 urllib3==1.24.1 werkzeug==0.14.1` | pass | ✅ pass: Python 3.6.15 Flask 1.0.2  |
| 1 | step 1: alembic 1.0 → 1.7, certifi 2018 → 2025.4.26, cffi 1.11 → 1.15, click 7.0 → 7.1, Flask-SQLAlchemy 2.3 → 2.5 | 3.6 | 12 | `alembic==1.7.7 certifi==2025.4.26 cffi==1.15.1 chardet==3.0.4 click==7.1.2 flask-misaka==1.0.0 flask-sqlalchemy==2.5.1 flask==1.0.2 gunicorn==19.9.0 idna==2.8 itsdangerous==1.1.0 jinja2==2.10.1 mako==1.0.7 markupsafe==1.1.0 misaka==2.1.1 psycopg2==2.7.3.2 pycparser==2.19 python-dotenv==0.10.1 python-editor==1.0.3 requests==2.21.0 six==1.12.0 sqlalchemy==1.3.0 urllib3==1.24.1 werkzeug==0.14.1` | pass | ✅ pass: Python 3.6.15 Flask 1.0.2  |
| 2 | step 2: Gunicorn 19.9 → 21.2, Jinja2 2.10.1 → 2.11, psycopg2 (source build) 2.7.3.2 → 2.9.8, pycparser 2.19 → 2.21, python-dotenv 0.10.1 → 0.20 | 3.6 | 12 | `alembic==1.7.7 certifi==2025.4.26 cffi==1.15.1 chardet==3.0.4 click==7.1.2 flask-misaka==1.0.0 flask-sqlalchemy==2.5.1 flask==1.0.2 gunicorn==21.2.0 idna==2.8 itsdangerous==1.1.0 jinja2==2.11.3 mako==1.0.7 markupsafe==1.1.0 misaka==2.1.1 psycopg2==2.9.8 pycparser==2.21 python-dotenv==0.20.0 python-editor==1.0.3 requests==2.21.0 six==1.12.0 sqlalchemy==1.3.0 urllib3==1.24.1 werkzeug==0.14.1` | pass | ✅ pass: Python 3.6.15 Flask 1.0.2  |
| 3 | step 3: Requests 2.21 → 2.27, six 1.12 → 1.17, Werkzeug 0.14 → 0.16 | 3.6 | 12 | `alembic==1.7.7 certifi==2025.4.26 cffi==1.15.1 chardet==3.0.4 click==7.1.2 flask-misaka==1.0.0 flask-sqlalchemy==2.5.1 flask==1.0.2 gunicorn==21.2.0 idna==2.8 itsdangerous==1.1.0 jinja2==2.11.3 mako==1.0.7 markupsafe==1.1.0 misaka==2.1.1 psycopg2==2.9.8 pycparser==2.21 python-dotenv==0.20.0 python-editor==1.0.3 requests==2.27.1 six==1.17.0 sqlalchemy==1.3.0 urllib3==1.24.1 werkzeug==0.16.1` | pass | ✅ pass: Python 3.6.15 Flask 1.0.2  |
| 4 | step 4: idna 2.8 → 3.10, urllib3 1.24 → 1.26.20 | 3.6 | 12 | `alembic==1.7.7 certifi==2025.4.26 cffi==1.15.1 chardet==3.0.4 click==7.1.2 flask-misaka==1.0.0 flask-sqlalchemy==2.5.1 flask==1.0.2 gunicorn==21.2.0 idna==3.10 itsdangerous==1.1.0 jinja2==2.11.3 mako==1.0.7 markupsafe==1.1.0 misaka==2.1.1 psycopg2==2.9.8 pycparser==2.21 python-dotenv==0.20.0 python-editor==1.0.3 requests==2.27.1 six==1.17.0 sqlalchemy==1.3.0 urllib3==1.26.20 werkzeug==0.16.1` | pass | ✅ pass: Python 3.6.15 Flask 1.0.2  |
| 5 | step 5: Python 3.6 → 3.7 | 3.7 | 12 | `alembic==1.7.7 certifi==2025.4.26 cffi==1.15.1 chardet==3.0.4 click==7.1.2 flask-misaka==1.0.0 flask-sqlalchemy==2.5.1 flask==1.0.4 gunicorn==21.2.0 idna==3.10 itsdangerous==1.1.0 jinja2==2.11.3 mako==1.0.7 markupsafe==1.1.1 misaka==2.1.1 psycopg2==2.9.8 pycparser==2.21 python-dotenv==0.20.0 python-editor==1.0.3 requests==2.27.1 six==1.17.0 sqlalchemy==1.3.15 urllib3==1.26.20 werkzeug==0.16.1` | pass | ✅ pass: Python 3.7.17 Flask 1.0.4  |
| 6 | step 6: Flask 1.0 → 1.1 — in lockstep with Werkzeug 0.16 → 1.0, SQLAlchemy 1.3.0 → 1.4 | 3.7 | 12 | `alembic==1.7.7 certifi==2025.4.26 cffi==1.15.1 chardet==3.0.4 click==7.1.2 flask-misaka==1.0.0 flask-sqlalchemy==2.5.1 flask==1.1.4 gunicorn==21.2.0 idna==3.10 itsdangerous==1.1.0 jinja2==2.11.3 mako==1.0.7 markupsafe==1.1.1 misaka==2.1.1 psycopg2==2.9.8 pycparser==2.21 python-dotenv==0.20.0 python-editor==1.0.3 requests==2.27.1 six==1.17.0 sqlalchemy==1.4.54 urllib3==1.26.20 werkzeug==1.0.1` | pass | ✅ pass: Python 3.7.17 Flask 1.1.4  |
| 7 | step 7: Flask 1.1 → 2.2 — in lockstep with click 7.1 → 8.0, itsdangerous 1.1 → 2.0, Jinja2 2.11 → 3.0, Werkzeug 1.0 → 2.2, Flask-SQLAlchemy 2.5 → 3.0, MarkupSafe 1.1 → 2.1 | 3.7 | 12 | `alembic==1.7.7 certifi==2025.4.26 cffi==1.15.1 chardet==3.0.4 click==8.0.4 flask-misaka==1.0.0 flask-sqlalchemy==3.0.5 flask==2.2.5 gunicorn==21.2.0 idna==3.10 itsdangerous==2.0.1 jinja2==3.0.3 mako==1.0.7 markupsafe==2.1.5 misaka==2.1.1 psycopg2==2.9.8 pycparser==2.21 python-dotenv==0.20.0 python-editor==1.0.3 requests==2.27.1 six==1.17.0 sqlalchemy==1.4.54 urllib3==1.26.20 werkzeug==2.2.3` | pass | ✅ pass: Python 3.7.17 Flask 2.2.5  |
| 8 | step 8: alembic 1.7 → 1.12, Gunicorn 21.2 → 23.0, psycopg2 (source build) 2.9.8 → 2.9.9, python-dotenv 0.20 → 0.21, Requests 2.27 → 2.31 | 3.7 | 12 | `alembic==1.12.1 certifi==2025.4.26 cffi==1.15.1 chardet==3.0.4 click==8.0.4 flask-misaka==1.0.0 flask-sqlalchemy==3.0.5 flask==2.2.5 gunicorn==23.0.0 idna==3.10 itsdangerous==2.0.1 jinja2==3.0.3 mako==1.0.7 markupsafe==2.1.5 misaka==2.1.1 psycopg2==2.9.9 pycparser==2.21 python-dotenv==0.21.1 python-editor==1.0.3 requests==2.31.0 six==1.17.0 sqlalchemy==1.4.54 urllib3==1.26.20 werkzeug==2.2.3` | pass | ✅ pass: Python 3.7.17 Flask 2.2.5  |
| 9 | step 9: Python 3.7 → 3.8 | 3.8 | 12 | `alembic==1.12.1 certifi==2025.4.26 cffi==1.15.1 chardet==3.0.4 click==8.0.4 flask-misaka==1.0.0 flask-sqlalchemy==3.0.5 flask==2.2.5 gunicorn==23.0.0 idna==3.10 itsdangerous==2.0.1 jinja2==3.0.3 mako==1.0.7 markupsafe==2.1.5 misaka==2.1.1 psycopg2==2.9.9 pycparser==2.21 python-dotenv==0.21.1 python-editor==1.0.3 requests==2.31.0 six==1.17.0 sqlalchemy==1.4.54 urllib3==1.26.20 werkzeug==2.2.3` | pass | ✅ pass: Python 3.8.20, Flask 2.2.5, Werkzeug 2.2.3, SQLAlchemy 1.4.54  |
| 10 | step 10: alembic 1.12 → 1.14, cffi 1.15 → 1.17, pycparser 2.21 → 2.23, python-dotenv 0.21 → 1.0, Requests 2.31 → 2.32.4 | 3.8 | 12 | `alembic==1.14.1 certifi==2025.4.26 cffi==1.17.1 chardet==3.0.4 click==8.0.4 flask-misaka==1.0.0 flask-sqlalchemy==3.0.5 flask==2.2.5 gunicorn==23.0.0 idna==3.10 itsdangerous==2.0.1 jinja2==3.0.3 mako==1.0.7 markupsafe==2.1.5 misaka==2.1.1 psycopg2==2.9.9 pycparser==2.23 python-dotenv==1.0.1 python-editor==1.0.3 requests==2.32.4 six==1.17.0 sqlalchemy==1.4.54 urllib3==1.26.20 werkzeug==2.2.3` | pass | ✅ pass: Python 3.8.20, Flask 2.2.5, Werkzeug 2.2.3, SQLAlchemy 1.4.54  |
| 11 | step 11: Python 3.8 → 3.12 | 3.12 | 12 | `alembic==1.14.1 certifi==2025.4.26 cffi==1.17.1 chardet==3.0.4 click==8.0.4 flask-misaka==1.0.0 flask-sqlalchemy==3.0.5 flask==2.2.5 gunicorn==23.0.0 idna==3.10 itsdangerous==2.0.1 jinja2==3.0.3 mako==1.0.7 markupsafe==2.1.5 misaka==2.1.1 psycopg2==2.9.9 pycparser==2.23 python-dotenv==1.0.1 python-editor==1.0.3 requests==2.32.4 six==1.17.0 sqlalchemy==1.4.54 urllib3==1.26.20 werkzeug==2.2.3` | pass | ✅ pass: Python 3.12.16, Flask 2.2.5, Werkzeug 2.2.3, SQLAlchemy 1.4.54  |

## History

Run: https://github.com/wanxinwanxin/lockstep/actions/runs/46795214150 (workflow
[`plan-proof.yml`](../.github/workflows/plan-proof.yml), re-run on every push that touches the planner or data).

| Repo | Planned stacks that deploy and run | The naive upgrade (end state in one deploy) |
|---|---|---|
| [testdrivenio/django-on-docker@19554beaf1](https://github.com/testdrivenio/django-on-docker/tree/19554beaf1) (2020) | **13 of 13** | doesn't install (Django 5.2 needs Python 3.10+) |
| [wagtail/bakerydemo@7803f451d2](https://github.com/wagtail/bakerydemo/tree/7803f451d2) (2021) | **38 of 38** | doesn't install (Django 5.2 needs Python 3.10+; the start runs 3.7) |

Latest run (Dec 2, evening, on the store with the import facts):
https://github.com/wanxinwanxin/lockstep/actions/runs/46973853391: django-on-docker **13 of 13**, bakerydemo **37 of 37**
(its plan now has 36 deploys; the 2021 app's own code again runs unchanged until the Django 4.0 step), and a Flask app,
MLH/mlh-hackathon-flask-starter@94ce6a8fb7, **8 of 8**: each stack installs every pin the resolver checked and serves the
app's home page through Flask's test client, the app's code unchanged (proof/check_flask_starter.sh). Its first run
failed the two Python 3.6 stacks, the unchanged start among them, in misaka 2.1.1's setup.py, which needs cffi first;
installing the pinned cffi first fixed both. The per-step tables below are from the 38-stack run above.

Latest run (Dec 2, night, with albumy added): https://github.com/wanxinwanxin/lockstep/actions/runs/47018037513, 70 of
70 jobs: django-on-docker **13 of 13**, bakerydemo **37 of 37**, the MLH Flask starter **8 of 8**, and a 2021
Flask photo app, greyli/albumy@dfb591fd50, **6 of 6**: each stack installs every pin and runs `create_app('testing')`,
its tables, and `/`, `/auth/login` and `/auth/register` through the test client (proof/check_albumy.sh). albumy is
planned through `lockstep verify` (its pins carry flask-whooshee 0.9.1, flask-moment 1.0.6 and watchdog 7 without
pathtools, each found by installing). Its first run (47016050841) failed step 5: pathtools 0.1.2's `setup.py` imports
`imp`, gone in Python 3.12, which verify had missed because uv reused a wheel built under 3.8; verify now keeps a cache
per Python. That is 13 + 37 + 8 + 6 = 64 planned stacks, one CI job each; the run's 70 jobs also count the plan job, a
summary and each repo's naive upgrade (4, all failing to install, as expected).

Latest run (Dec 2, late night, Flask as a framework and at most 5 unrelated moves per deploy):
https://github.com/wanxinwanxin/lockstep/actions/runs/47033610855, 74 of 74 jobs: django-on-docker **13 of 13**,
bakerydemo **37 of 37** (fresh template sites; its own 2021 code still breaks at 3 steps), the MLH Flask starter **12 of
12** (its 17-package first deploy is now four), and albumy **6 of 6**: 68 planned stacks, plus the plan job, a summary and
4 naive upgrades, all failing to install, as expected.

Latest run (Dec 4, night, SQLAlchemy 1.4 a breaking release):
https://github.com/wanxinwanxin/lockstep/actions/runs/47463481768, 71 of 71 jobs: albumy **7 of 7** (SQLAlchemy 1.3.15 →
1.3.24 is now its own deploy, before the Flask 2.2 lockstep that takes it to 1.4), the MLH Flask starter **12 of 12** (its
Flask 1.1 lockstep now takes SQLAlchemy straight to 1.4, flagged BREAKING), django-on-docker **13 of 13** and
bakerydemo **37 of 37**: 69 planned stacks, plus the plan job and a summary.

Latest run (Dec 6, Django's docs' database floors counted like a bare `>=`):
https://github.com/wanxinwanxin/lockstep/actions/runs/47651880941, 73 of 73 jobs: bakerydemo **39 of 39** (its plan now moves PostgreSQL up with Django, 9.6 → 10 → 11 → 16,
38 deploys; its own 2021 code again runs unchanged until the Django 4.0 step, now step 14), django-on-docker **13 of 13**,
the MLH Flask starter **12 of 12** and albumy **7 of 7**: 71 planned stacks, plus the plan job and a summary.

Run (Dec 6, night, a missing field is never a declaration):
https://github.com/wanxinwanxin/lockstep/actions/runs/47745522701, 73 of 73 jobs: albumy **7 of 7** (its plan now moves
Flask-Mail to 0.10, which declares its Python, in step 1, and python-dotenv in step 2), bakerydemo **39 of 39**,
django-on-docker **13 of 13** and the MLH Flask starter **12 of 12**: 71 planned stacks, plus the plan job and a summary.

Run of Dec 8, morning (13 breaking releases read from the packages' changelogs):
https://github.com/wanxinwanxin/lockstep/actions/runs/48048782156, 73 of 73 jobs: albumy **7 of 7** (its plan now moves
Flask-SQLAlchemy to 2.5 in step 1 and SQLAlchemy 1.4 in a deploy of its own, step 3, since Werkzeug 2.1 and
Flask-SQLAlchemy 3.0 became breaking releases), bakerydemo **39 of 39**, django-on-docker **13 of 13** and the MLH
Flask starter **12 of 12**: 71 planned stacks, plus the plan job and a summary; prove: 1,094 edges, none unmet.

Run of Dec 8, afternoon (commit a366ac3: Django 2.0 and 6.0 and five DRF releases added as breaking releases, 46
in all): https://github.com/wanxinwanxin/lockstep/actions/runs/48127537394, 73 of 73 jobs: the four repos' plans are
unchanged and deploy as before (albumy **7 of 7**, bakerydemo **39 of 39**, django-on-docker **13 of 13**, the MLH Flask
starter **12 of 12**: 71 planned stacks). Two example plans changed and Relate proves every saved step of both:
priya-shop (14 deploys, was 13: the DRF 3.15.1 bridge is a BREAKING deploy of its own, as it crosses DRF 3.14) 140 edges
and dashboard-2022 (9 deploys, was 8) 63 edges; prove over the six plans: 1,111 edges over 90 steps, none unmet.

Run of Dec 8, evening (commit 7190ea8: Django 2.1, 3.1, 4.1, 5.1 and 6.1 added as breaking releases, 51 in all;
the example plans' Django x.1 steps gain BREAKING, no step added or moved):
https://github.com/wanxinwanxin/lockstep/actions/runs/48177586520, 73 of 73 jobs: the four repos' plans and pins are
unchanged and deploy as before (albumy **7 of 7**, bakerydemo **39 of 39**, django-on-docker **13 of 13**, the MLH Flask
starter **12 of 12**: 71 planned stacks); prove over the six plans: 1,111 edges over 90 steps, none unmet.

Latest run (Dec 9, on commit a00f168, branch held-major: a library crosses a major only when its own major has no
release for the goal's stack; albumy's step 2 moves python-dateutil 2.8 → 2.9, not 3.0, and no other plan changes):
https://github.com/wanxinwanxin/lockstep/actions/runs/48340764565, 73 of 73 jobs: albumy **7 of 7** (its new step-2
stack, `python-dateutil==2.9.0.post0`, deploys and runs, through Python 3.12 at step 6), bakerydemo **39 of 39**,
django-on-docker **13 of 13**, the MLH Flask starter **12 of 12**: 71 planned stacks; prove over the six plans: 1,111
edges over 90 steps, none unmet.

(The tables above come from the 38-stack run, when a "naive" job still ran.)
