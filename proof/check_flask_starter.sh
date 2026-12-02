#!/usr/bin/env bash
# MLH/mlh-hackathon-flask-starter: install one planned stack (every pin the resolver checked) and run the app as it was:
# the app factory against a fresh PostgreSQL (its models are created), then the home page through Flask's test client.
PRE=$(echo "$PINS" | tr ' ' '\n' | grep -E '^cffi==' || true)  # misaka's setup.py needs cffi before it runs
source "$(dirname "$0")/common.sh"
cd "$APP"
export DATABASE_URL="postgresql://hello:hello@$PGHOST:5432/hello" SECRET_KEY=ci-only FLASK_ENV=production
out=$($py - <<'PY' 2>&1
import sys
from app.app import create_app
app = create_app()
codes = {page: app.test_client().get(page).status_code for page in ["/"]}
print(codes)
sys.exit(0 if all(c == 200 for c in codes.values()) else 1)
PY
) || fail "app: $(echo "$out" | tail -3)"
passed "$($py -c "import sys; from importlib.metadata import version as v; print(f'Python {sys.version.split()[0]}, Flask {v(\"flask\")}, Werkzeug {v(\"werkzeug\")}, SQLAlchemy {v(\"sqlalchemy\")}')" 2>/dev/null || $py -c "import sys, flask; print('Python', sys.version.split()[0], 'Flask', flask.__version__)")"
