# Shared by proof/check_*.sh. Inputs (env): ID, N, LABEL, STACK, PY, PG, PINS, EXPECT (pass|fail), APP (the app's
# checkout), OUT (result JSON), PGHOST (the postgres service). Runs inside a python:<PY> container.
set -uo pipefail
APP_OUTCOME="${APP_OUTCOME:-}"; APP_DETAIL="${APP_DETAIL:-}"
clean() { echo "$1" | tr -d '"\\' | tr '\n' ' ' | cut -c1-300; }
result() {
  printf '{"id":"%s","stack":"%s","n":"%s","label":"%s","python":"%s","postgresql":"%s","pins":"%s","expect":"%s","outcome":"%s","detail":"%s","app_outcome":"%s","app_detail":"%s"}\n' \
    "$ID" "$STACK" "$N" "$LABEL" "$PY" "$PG" "$PINS" "$EXPECT" "$1" "$(clean "$2")" "$APP_OUTCOME" "$(clean "$APP_DETAIL")" > "$OUT"
}
fail() { result fail "$1"; echo "FAIL: $1"; if [ "$EXPECT" = fail ]; then exit 0; else exit 1; fi; }
passed() { result pass "$1"; echo "PASS: $1"; if [ "$EXPECT" = fail ]; then echo "(expected to fail)"; exit 1; fi; exit 0; }
# The planned pins, in a fresh venv on this container's Python (python:<PY>, as the 2020-21 repos deployed on)
py=/tmp/step-venv/bin/python
# PRE: pins a source build needs at setup time (misaka's setup_requires cffi, which old pip doesn't install first)
new_venv() { rm -rf /tmp/step-venv && python3 -m venv /tmp/step-venv && { [ -z "${PRE:-}" ] || $py -m pip install -q --disable-pip-version-check $PRE; } && $py -m pip install -q --disable-pip-version-check "$@"; }
log=$(new_venv $PINS 2>&1) || fail "install: $( (echo "$log" | grep -m2 -E 'No matching distribution|Could not find a version|ResolutionImpossible|conflict') || echo "$log" | grep -m2 -i error)"
get_pages() {  # GET each path with Django's test client; all must answer 200
  PAGES="$*" $py manage.py shell -c "
import os, sys
from django.test import Client
codes = {}
for page in os.environ['PAGES'].split():  # a loop, not a comprehension: Django < 3.2's shell -c can't see imports there
    codes[page] = Client().get(page).status_code
print(codes)
sys.exit(0 if all(c == 200 for c in codes.values()) else 1)" 2>&1 | tail -3
}
