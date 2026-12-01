# Plan proof: testdrivenio/django-on-docker@19554beaf1

**13 of 13 planned stacks deploy and run** (install, Django checks, migrations on the step's PostgreSQL, two pages served).

| # | stack | Python | PostgreSQL | pins | expected | outcome |
|---|---|---|---|---|---|---|
| 0 | start (2020) | 3.8 | 12 | `django==3.0.14 gunicorn==20.0.4 psycopg2-binary==2.8.6` | pass | ✅ pass: Python 3.8.20, Django 3.0.14, gunicorn 20.0.4, psycopg2 2.8.6  |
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
| naive | naive: the end state in one deploy, on Python 3.8 | 3.8 | 16 | `django==5.2.19 gunicorn==23.0.0 psycopg2-binary==2.9.10` | fail | ✅ fail: install: error: No solution found when resolving dependencies   cause: Because the current Python version (3.8.20) does not satisfy Python>=3.10 and django==5.2 |

Run: https://github.com/wanxinwanxin/lockstep/actions/runs/46764935384 (workflow
[`plan-proof.yml`](../.github/workflows/plan-proof.yml), re-run on every push that touches the planner or data).
Each stack runs in its own job, with its own Python (via `uv`) and a `postgres:<version>` service: install the
planned pins, `manage.py check`, `migrate` on a fresh database, then `GET /` and `GET /admin/login/` through
gunicorn must return 200. This checks that each deploy installs and runs; it doesn't migrate production data
between PostgreSQL versions or run the app's own tests (it has none).

## What the first run found

The first run ([46763491955](https://github.com/wanxinwanxin/lockstep/actions/runs/46763491955)) deployed 12 of
13 stacks. Step 2 then was "psycopg2-binary 2.8.6 → 2.9.10" while Django was still 3.0, and `migrate` failed:

```
AssertionError: database connection isn't set to UTC
```

Neither package declares the conflict, so the graph called that step declared-compatible. It is
[Django ticket #32856](https://code.djangoproject.com/ticket/32856): psycopg2 2.9 breaks Django 2.2 and 3.0.
That fact is now curated (`data/curated/psycopg2-binary-2.9-django.yml`), the plan moves Django to 3.1 first,
and the second run deploys 13 of 13.
