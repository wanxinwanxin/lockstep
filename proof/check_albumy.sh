#!/usr/bin/env bash
# greyli/albumy: install one planned stack (every pin the resolver checked, with the raises lockstep verify found) and run
# the app as it was: create_app('testing') on SQLite in memory, its tables created, then pages through the test client.
source "$(dirname "$0")/common.sh"
cd "$APP"
out=$($py - <<'PY' 2>&1
import sys
from albumy import create_app
from albumy.extensions import db
app = create_app("testing")
with app.app_context():
    db.create_all()
    codes = {page: app.test_client().get(page).status_code for page in ["/", "/auth/login", "/auth/register"]}
print(codes)
sys.exit(0 if all(c == 200 for c in codes.values()) else 1)
PY
) || fail "app: $(echo "$out" | tail -3)"
passed "$($py -c "import sys; from importlib.metadata import version as v; print(f'Python {sys.version.split()[0]}, Flask {v(\"flask\")}, Werkzeug {v(\"werkzeug\")}, Jinja2 {v(\"jinja2\")}, Flask-Login {v(\"flask-login\")}')" 2>/dev/null)"
