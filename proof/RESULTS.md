# Plan proof: every planned stack, deployed and run

Workflow [`plan-proof.yml`](../.github/workflows/plan-proof.yml), re-run on every push that touches the planner or
data. Latest: https://github.com/wanxinwanxin/lockstep/actions/runs/47463481768, **69 of 69 planned stacks**:

| Repo | Planned stacks that deploy and run | What runs |
|---|---|---|
| [testdrivenio/django-on-docker@19554beaf1](https://github.com/testdrivenio/django-on-docker/tree/19554beaf1) (2020) | **13 of 13** | the 2020 app's own code: checks, migrations, two pages |
| [wagtail/bakerydemo@7803f451d2](https://github.com/wagtail/bakerydemo/tree/7803f451d2) (2021) | **37 of 37** | a fresh site from each Wagtail's own template, with the plan's pins; the 2021 app's own code, run separately and not counted, breaks at 3 steps (flagged BREAKING) |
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
`COMPATIBLE_WITH` edge, [the query](../docs/cypher.md#prove-a-plan)): 1,054 requirement edges over 86 steps, none unmet
([run 47197512149](https://github.com/wanxinwanxin/lockstep/actions/runs/47197512149)).

## What the runs found

1. **psycopg2 2.9 breaks Django 3.0.** The first run
   ([46763491955](https://github.com/wanxinwanxin/lockstep/actions/runs/46763491955)) deployed 12 of 13
   django-on-docker stacks: with psycopg2 2.9 and Django 3.0, `migrate` failed with *"database connection isn't set to
   UTC"*. Neither package declares it ([Django #32856](https://code.djangoproject.com/ticket/32856)). It is now a
   curated fact, and the plan moves Django to 3.1 first.
2. **Where bakerydemo's own code must change.** Unchanged, the 2021 app runs on steps 0–12, then breaks at Django 4.0
   (`django.conf.urls.url` removed), at Wagtail 5.0 (`wagtail.core` removed) and at Wagtail 6.0 (ModelAdmin removed).
   The packages work together at every step (38 of 38): these are API removals in the app's code. Each is now in
   [`breaking.yml`](../data/curated/breaking.yml), so the plan flags those steps BREAKING, with the release notes.

## Details: bakerydemo-2021

**38 of 38 planned stacks deploy and run.**

The 2021 app's own code, unchanged, runs on 13 of 38; first failure at step 13: Django 3.2 → 4.0: check: ImportError: cannot import name 'url' from 'django.conf.urls' (/tmp/step-venv/lib/python3.10/site-packages/django/conf/urls/__init__.py) .

| # | stack | Python | PostgreSQL | pins | expected | outcome | app unchanged |
|---|---|---|---|---|---|---|---|
| 0 | start | 3.7 | 9.6 | `django-storages==1.8 django==3.1.14 psycopg2==2.7.7 wagtail==2.13.5 whitenoise==5.0.1` | pass | ✅ pass: Python 3.7.17, Django 3.1.14, Wagtail 2.13.5, psycopg2 2.7.7  | pass checks, migrations and the admin login page run unchanged  |
| 1 | step 1: psycopg2 (source build) 2.7.7 → 2.9.9 | 3.7 | 9.6 | `django-storages==1.8 django==3.1.14 psycopg2==2.9.9 wagtail==2.13.5 whitenoise==5.0.1` | pass | ✅ pass: Python 3.7.17, Django 3.1.14, Wagtail 2.13.5, psycopg2 2.9.9  | pass checks, migrations and the admin login page run unchanged  |
| 2 | step 2: Wagtail 2.13 → 2.14 | 3.7 | 9.6 | `django-storages==1.8 django==3.1.14 psycopg2==2.9.9 wagtail==2.14.2 whitenoise==5.0.1` | pass | ✅ pass: Python 3.7.17, Django 3.1.14, Wagtail 2.14.2, psycopg2 2.9.9  | pass checks, migrations and the admin login page run unchanged  |
| 3 | step 3: Wagtail 2.14 → 2.15 | 3.7 | 9.6 | `django-storages==1.8 django==3.1.14 psycopg2==2.9.9 wagtail==2.15.6 whitenoise==5.0.1` | pass | ✅ pass: Python 3.7.17, Django 3.1.14, Wagtail 2.15.6, psycopg2 2.9.9  | pass checks, migrations and the admin login page run unchanged  |
| 4 | step 4: django-storages 1.8 → 1.12 | 3.7 | 9.6 | `django-storages==1.12.3 django==3.1.14 psycopg2==2.9.9 wagtail==2.15.6 whitenoise==5.0.1` | pass | ✅ pass: Python 3.7.17, Django 3.1.14, Wagtail 2.15.6, psycopg2 2.9.9  | pass checks, migrations and the admin login page run unchanged  |
| 5 | step 5: WhiteNoise 5.0 → 6.0 | 3.7 | 9.6 | `django-storages==1.12.3 django==3.1.14 psycopg2==2.9.9 wagtail==2.15.6 whitenoise==6.0.0` | pass | ✅ pass: Python 3.7.17, Django 3.1.14, Wagtail 2.15.6, psycopg2 2.9.9  | pass checks, migrations and the admin login page run unchanged  |
| 6 | step 6: Django 3.1 → 3.2 | 3.7 | 9.6 | `django-storages==1.12.3 django==3.2.25 psycopg2==2.9.9 wagtail==2.15.6 whitenoise==6.0.0` | pass | ✅ pass: Python 3.7.17, Django 3.2.25, Wagtail 2.15.6, psycopg2 2.9.9  | pass checks, migrations and the admin login page run unchanged  |
| 7 | step 7: Wagtail 2.15 → 2.16 | 3.7 | 9.6 | `django-storages==1.12.3 django==3.2.25 psycopg2==2.9.9 wagtail==2.16.3 whitenoise==6.0.0` | pass | ✅ pass: Python 3.7.17, Django 3.2.25, Wagtail 2.16.3, psycopg2 2.9.9  | pass checks, migrations and the admin login page run unchanged  |
| 8 | step 8: Wagtail 2.16 → 3.0 | 3.7 | 9.6 | `django-storages==1.12.3 django==3.2.25 psycopg2==2.9.9 wagtail==3.0.3 whitenoise==6.0.0` | pass | ✅ pass: Python 3.7.17, Django 3.2.25, Wagtail 3.0.3, psycopg2 2.9.9  | pass checks, migrations and the admin login page run unchanged  |
| 9 | step 9: Wagtail 3.0 → 4.0 | 3.7 | 9.6 | `django-storages==1.12.3 django==3.2.25 psycopg2==2.9.9 wagtail==4.0.4 whitenoise==6.0.0` | pass | ✅ pass: Python 3.7.17, Django 3.2.25, Wagtail 4.0.4, psycopg2 2.9.9  | pass checks, migrations and the admin login page run unchanged  |
| 10 | step 10: PostgreSQL 9.6 → 16 | 3.7 | 16 | `django-storages==1.12.3 django==3.2.25 psycopg2==2.9.9 wagtail==4.0.4 whitenoise==6.0.0` | pass | ✅ pass: Python 3.7.17, Django 3.2.25, Wagtail 4.0.4, psycopg2 2.9.9  | pass checks, migrations and the admin login page run unchanged  |
| 11 | step 11: django-storages 1.12 → 1.13 | 3.7 | 16 | `django-storages==1.13.2 django==3.2.25 psycopg2==2.9.9 wagtail==4.0.4 whitenoise==6.0.0` | pass | ✅ pass: Python 3.7.17, Django 3.2.25, Wagtail 4.0.4, psycopg2 2.9.9  | pass checks, migrations and the admin login page run unchanged  |
| 12 | step 12: Python 3.7 → 3.10 | 3.10 | 16 | `django-storages==1.13.2 django==3.2.25 psycopg2==2.9.9 wagtail==4.0.4 whitenoise==6.0.0` | pass | ✅ pass: Python 3.10.22, Django 3.2.25, Wagtail 4.0.4, psycopg2 2.9.9  | pass checks, migrations and the admin login page run unchanged  |
| 13 | step 13: Django 3.2 → 4.0 | 3.10 | 16 | `django-storages==1.13.2 django==4.0.10 psycopg2==2.9.9 wagtail==4.0.4 whitenoise==6.0.0` | pass | ✅ pass: Python 3.10.22, Django 4.0.10, Wagtail 4.0.4, psycopg2 2.9.9  | fail check: ImportError: cannot import name 'url' from 'django.conf.urls' (/tmp/step-venv/lib/python3.10/ |
| 14 | step 14: WhiteNoise 6.0 → 6.7 | 3.10 | 16 | `django-storages==1.13.2 django==4.0.10 psycopg2==2.9.9 wagtail==4.0.4 whitenoise==6.7.0` | pass | ✅ pass: Python 3.10.22, Django 4.0.10, Wagtail 4.0.4, psycopg2 2.9.9  | fail check: ImportError: cannot import name 'url' from 'django.conf.urls' (/tmp/step-venv/lib/python3.10/ |
| 15 | step 15: Django 4.0 → 4.1 | 3.10 | 16 | `django-storages==1.13.2 django==4.1.13 psycopg2==2.9.9 wagtail==4.0.4 whitenoise==6.7.0` | pass | ✅ pass: Python 3.10.22, Django 4.1.13, Wagtail 4.0.4, psycopg2 2.9.9  | fail check: ImportError: cannot import name 'url' from 'django.conf.urls' (/tmp/step-venv/lib/python3.10/ |
| 16 | step 16: django-storages 1.13 → 1.14 | 3.10 | 16 | `django-storages==1.14.6 django==4.1.13 psycopg2==2.9.9 wagtail==4.0.4 whitenoise==6.7.0` | pass | ✅ pass: Python 3.10.22, Django 4.1.13, Wagtail 4.0.4, psycopg2 2.9.9  | fail check: ImportError: cannot import name 'url' from 'django.conf.urls' (/tmp/step-venv/lib/python3.10/ |
| 17 | step 17: Wagtail 4.0 → 4.1 | 3.10 | 16 | `django-storages==1.14.6 django==4.1.13 psycopg2==2.9.9 wagtail==4.1.9 whitenoise==6.7.0` | pass | ✅ pass: Python 3.10.22, Django 4.1.13, Wagtail 4.1.9, psycopg2 2.9.9  | fail check: ImportError: cannot import name 'url' from 'django.conf.urls' (/tmp/step-venv/lib/python3.10/ |
| 18 | step 18: Wagtail 4.1 → 4.2 | 3.10 | 16 | `django-storages==1.14.6 django==4.1.13 psycopg2==2.9.9 wagtail==4.2.4 whitenoise==6.7.0` | pass | ✅ pass: Python 3.10.22, Django 4.1.13, Wagtail 4.2.4, psycopg2 2.9.9  | fail check: ImportError: cannot import name 'url' from 'django.conf.urls' (/tmp/step-venv/lib/python3.10/ |
| 19 | step 19: Wagtail 4.2 → 5.0 | 3.10 | 16 | `django-storages==1.14.6 django==4.1.13 psycopg2==2.9.9 wagtail==5.0.5 whitenoise==6.7.0` | pass | ✅ pass: Python 3.10.22, Django 4.1.13, Wagtail 5.0.5, psycopg2 2.9.9  | fail check: ModuleNotFoundError: No module named 'wagtail.core'  |
| 20 | step 20: Django 4.1 → 4.2 | 3.10 | 16 | `django-storages==1.14.6 django==4.2.30 psycopg2==2.9.9 wagtail==5.0.5 whitenoise==6.7.0` | pass | ✅ pass: Python 3.10.22, Django 4.2.30, Wagtail 5.0.5, psycopg2 2.9.9  | fail check: ModuleNotFoundError: No module named 'wagtail.core'  |
| 21 | step 21: WhiteNoise 6.7 → 6.12 | 3.10 | 16 | `django-storages==1.14.6 django==4.2.30 psycopg2==2.9.9 wagtail==5.0.5 whitenoise==6.12.0` | pass | ✅ pass: Python 3.10.22, Django 4.2.30, Wagtail 5.0.5, psycopg2 2.9.9  | fail check: ModuleNotFoundError: No module named 'wagtail.core'  |
| 22 | step 22: Wagtail 5.0 → 5.1 | 3.10 | 16 | `django-storages==1.14.6 django==4.2.30 psycopg2==2.9.9 wagtail==5.1.3 whitenoise==6.12.0` | pass | ✅ pass: Python 3.10.22, Django 4.2.30, Wagtail 5.1.3, psycopg2 2.9.9  | fail check: ModuleNotFoundError: No module named 'wagtail.core'  |
| 23 | step 23: Wagtail 5.1 → 5.2 | 3.10 | 16 | `django-storages==1.14.6 django==4.2.30 psycopg2==2.9.9 wagtail==5.2.8 whitenoise==6.12.0` | pass | ✅ pass: Python 3.10.22, Django 4.2.30, Wagtail 5.2.8, psycopg2 2.9.9  | fail check: ModuleNotFoundError: No module named 'wagtail.core'  |
| 24 | step 24: Django 4.2 → 5.0 | 3.10 | 16 | `django-storages==1.14.6 django==5.0.14 psycopg2==2.9.9 wagtail==5.2.8 whitenoise==6.12.0` | pass | ✅ pass: Python 3.10.22, Django 5.0.14, Wagtail 5.2.8, psycopg2 2.9.9  | fail check: ModuleNotFoundError: No module named 'wagtail.core'  |
| 25 | step 25: Wagtail 5.2 → 6.0 | 3.10 | 16 | `django-storages==1.14.6 django==5.0.14 psycopg2==2.9.9 wagtail==6.0.6 whitenoise==6.12.0` | pass | ✅ pass: Python 3.10.22, Django 5.0.14, Wagtail 6.0.6, psycopg2 2.9.9  | fail check: ModuleNotFoundError: No module named 'wagtail.contrib.modeladmin'  |
| 26 | step 26: Wagtail 6.0 → 6.1 | 3.10 | 16 | `django-storages==1.14.6 django==5.0.14 psycopg2==2.9.9 wagtail==6.1.3 whitenoise==6.12.0` | pass | ✅ pass: Python 3.10.22, Django 5.0.14, Wagtail 6.1.3, psycopg2 2.9.9  | fail check: ModuleNotFoundError: No module named 'wagtail.contrib.modeladmin'  |
| 27 | step 27: Wagtail 6.1 → 6.2 | 3.10 | 16 | `django-storages==1.14.6 django==5.0.14 psycopg2==2.9.9 wagtail==6.2.4 whitenoise==6.12.0` | pass | ✅ pass: Python 3.10.22, Django 5.0.14, Wagtail 6.2.4, psycopg2 2.9.9  | fail check: ModuleNotFoundError: No module named 'wagtail.contrib.modeladmin'  |
| 28 | step 28: Wagtail 6.2 → 6.3 | 3.10 | 16 | `django-storages==1.14.6 django==5.0.14 psycopg2==2.9.9 wagtail==6.3.8 whitenoise==6.12.0` | pass | ✅ pass: Python 3.10.22, Django 5.0.14, Wagtail 6.3.8, psycopg2 2.9.9  | fail check: ModuleNotFoundError: No module named 'wagtail.contrib.modeladmin'  |
| 29 | step 29: Django 5.0 → 5.1 | 3.10 | 16 | `django-storages==1.14.6 django==5.1.15 psycopg2==2.9.9 wagtail==6.3.8 whitenoise==6.12.0` | pass | ✅ pass: Python 3.10.22, Django 5.1.15, Wagtail 6.3.8, psycopg2 2.9.9  | fail check: ModuleNotFoundError: No module named 'wagtail.contrib.modeladmin'  |
| 30 | step 30: Wagtail 6.3 → 6.4 | 3.10 | 16 | `django-storages==1.14.6 django==5.1.15 psycopg2==2.9.9 wagtail==6.4.2 whitenoise==6.12.0` | pass | ✅ pass: Python 3.10.22, Django 5.1.15, Wagtail 6.4.2, psycopg2 2.9.9  | fail check: ModuleNotFoundError: No module named 'wagtail.contrib.modeladmin'  |
| 31 | step 31: Wagtail 6.4 → 7.0 | 3.10 | 16 | `django-storages==1.14.6 django==5.1.15 psycopg2==2.9.9 wagtail==7.0.10 whitenoise==6.12.0` | pass | ✅ pass: Python 3.10.22, Django 5.1.15, Wagtail 7.0.10, psycopg2 2.9.9  | fail check: ModuleNotFoundError: No module named 'wagtail.contrib.modeladmin'  |
| 32 | step 32: Django 5.1 → 5.2 | 3.10 | 16 | `django-storages==1.14.6 django==5.2.19 psycopg2==2.9.9 wagtail==7.0.10 whitenoise==6.12.0` | pass | ✅ pass: Python 3.10.22, Django 5.2.19, Wagtail 7.0.10, psycopg2 2.9.9  | fail check: ModuleNotFoundError: No module named 'wagtail.contrib.modeladmin'  |
| 33 | step 33: Wagtail 7.0 → 7.1 | 3.10 | 16 | `django-storages==1.14.6 django==5.2.19 psycopg2==2.9.9 wagtail==7.1.3 whitenoise==6.12.0` | pass | ✅ pass: Python 3.10.22, Django 5.2.19, Wagtail 7.1.3, psycopg2 2.9.9  | fail check: ModuleNotFoundError: No module named 'wagtail.contrib.modeladmin'  |
| 34 | step 34: Wagtail 7.1 → 7.2 | 3.10 | 16 | `django-storages==1.14.6 django==5.2.19 psycopg2==2.9.9 wagtail==7.2.3 whitenoise==6.12.0` | pass | ✅ pass: Python 3.10.22, Django 5.2.19, Wagtail 7.2.3, psycopg2 2.9.9  | fail check: ModuleNotFoundError: No module named 'wagtail.contrib.modeladmin'  |
| 35 | step 35: Wagtail 7.2 → 7.3 | 3.10 | 16 | `django-storages==1.14.6 django==5.2.19 psycopg2==2.9.9 wagtail==7.3.4 whitenoise==6.12.0` | pass | ✅ pass: Python 3.10.22, Django 5.2.19, Wagtail 7.3.4, psycopg2 2.9.9  | fail check: ModuleNotFoundError: No module named 'wagtail.contrib.modeladmin'  |
| 36 | step 36: Wagtail 7.3 → 7.4 | 3.10 | 16 | `django-storages==1.14.6 django==5.2.19 psycopg2==2.9.9 wagtail==7.4.4 whitenoise==6.12.0` | pass | ✅ pass: Python 3.10.22, Django 5.2.19, Wagtail 7.4.4, psycopg2 2.9.9  | fail check: ModuleNotFoundError: No module named 'wagtail.contrib.modeladmin'  |
| 37 | step 37: Python 3.10 → 3.12 | 3.12 | 16 | `django-storages==1.14.6 django==5.2.19 psycopg2==2.9.9 wagtail==7.4.4 whitenoise==6.12.0` | pass | ✅ pass: Python 3.12.16, Django 5.2.19, Wagtail 7.4.4, psycopg2 2.9.9  | fail check: ModuleNotFoundError: No module named 'wagtail.contrib.modeladmin'  |
| naive | naive: the end state in one deploy, on Python 3.7 | 3.7 | 16 | `django-storages==1.14.6 django==5.2.19 psycopg2==2.9.9 wagtail==7.4.4 whitenoise==6.12.0` | fail | ✅ fail: install: ERROR: Could not find a version that satisfies the requirement django==5.2.19 (from versions: 1.1.3, 1.1.4, 1.2, 1.2.1, 1.2.2, 1.2. |    |

## Details: django-on-docker-2020

**13 of 13 planned stacks deploy and run.**

| # | stack | Python | PostgreSQL | pins | expected | outcome |
|---|---|---|---|---|---|---|
| 0 | start | 3.8 | 12 | `django==3.0.14 gunicorn==20.0.4 psycopg2-binary==2.8.6` | pass | ✅ pass: Python 3.8.20, Django 3.0.14, gunicorn 20.0.4, psycopg2 2.8.6  |
| 1 | step 1: Gunicorn 20.0.4 → 23.0 | 3.8 | 12 | `django==3.0.14 gunicorn==23.0.0 psycopg2-binary==2.8.6` | pass | ✅ pass: Python 3.8.20, Django 3.0.14, gunicorn 23.0.0, psycopg2 2.8.6  |
| 2 | step 2: Django 3.0 → 3.1 | 3.8 | 12 | `django==3.1.14 gunicorn==23.0.0 psycopg2-binary==2.8.6` | pass | ✅ pass: Python 3.8.20, Django 3.1.14, gunicorn 23.0.0, psycopg2 2.8.6  |
| 3 | step 3: psycopg2-binary 2.8.6 → 2.9.10 | 3.8 | 12 | `django==3.1.14 gunicorn==23.0.0 psycopg2-binary==2.9.10` | pass | ✅ pass: Python 3.8.20, Django 3.1.14, gunicorn 23.0.0, psycopg2 2.9.10  |
| 4 | step 4: Django 3.1 → 3.2 | 3.8 | 12 | `django==3.2.25 gunicorn==23.0.0 psycopg2-binary==2.9.10` | pass | ✅ pass: Python 3.8.20, Django 3.2.25, gunicorn 23.0.0, psycopg2 2.9.10  |
| 5 | step 5: Django 3.2 → 4.0 | 3.8 | 12 | `django==4.0.10 gunicorn==23.0.0 psycopg2-binary==2.9.10` | pass | ✅ pass: Python 3.8.20, Django 4.0.10, gunicorn 23.0.0, psycopg2 2.9.10  |
| 6 | step 6: Django 4.0 → 4.1 | 3.8 | 12 | `django==4.1.13 gunicorn==23.0.0 psycopg2-binary==2.9.10` | pass | ✅ pass: Python 3.8.20, Django 4.1.13, gunicorn 23.0.0, psycopg2 2.9.10  |
| 7 | step 7: Django 4.1 → 4.2 | 3.8 | 12 | `django==4.2.30 gunicorn==23.0.0 psycopg2-binary==2.9.10` | pass | ✅ pass: Python 3.8.20, Django 4.2.30, gunicorn 23.0.0, psycopg2 2.9.10  |
| 8 | step 8: Python 3.8 → 3.12 | 3.12 | 12 | `django==4.2.30 gunicorn==23.0.0 psycopg2-binary==2.9.10` | pass | ✅ pass: Python 3.12.16, Django 4.2.30, gunicorn 23.0.0, psycopg2 2.9.10  |
| 9 | step 9: Django 4.2 → 5.0 | 3.12 | 12 | `django==5.0.14 gunicorn==23.0.0 psycopg2-binary==2.9.10` | pass | ✅ pass: Python 3.12.16, Django 5.0.14, gunicorn 23.0.0, psycopg2 2.9.10  |
| 10 | step 10: PostgreSQL 12 → 16 | 3.12 | 16 | `django==5.0.14 gunicorn==23.0.0 psycopg2-binary==2.9.10` | pass | ✅ pass: Python 3.12.16, Django 5.0.14, gunicorn 23.0.0, psycopg2 2.9.10  |
| 11 | step 11: Django 5.0 → 5.1 | 3.12 | 16 | `django==5.1.15 gunicorn==23.0.0 psycopg2-binary==2.9.10` | pass | ✅ pass: Python 3.12.16, Django 5.1.15, gunicorn 23.0.0, psycopg2 2.9.10  |
| 12 | step 12: Django 5.1 → 5.2 | 3.12 | 16 | `django==5.2.19 gunicorn==23.0.0 psycopg2-binary==2.9.10` | pass | ✅ pass: Python 3.12.16, Django 5.2.19, gunicorn 23.0.0, psycopg2 2.9.10  |
| naive | naive: the end state in one deploy, on Python 3.8 | 3.8 | 16 | `django==5.2.19 gunicorn==23.0.0 psycopg2-binary==2.9.10` | fail | ✅ fail: install: ERROR: Could not find a version that satisfies the requirement django==5.2.19 (from versions: 1.1.3, 1.1.4, 1.2, 1.2.1, 1.2.2, 1.2. |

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

(The tables above come from the 38-stack run, when a "naive" job still ran.)
