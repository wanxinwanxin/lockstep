---
type: Release
cycle: "4.1"
latest: 4.1.1
lts: false
name: flask-socketio-4.1
needs:
  - python-socketio<=4.3.0,>=4.0.0
product: flask-socketio
registry_source: https://pypi.org/project/flask-socketio/4.1.1/
released:
  __type: date
  value: 2019-06-09
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/flask-socketio/4.1.1/
    target: "[[Release/flask-0.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-socketio/4.1.1/
    target: "[[Release/flask-0.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-socketio/4.1.1/
    target: "[[Release/flask-0.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-socketio/4.1.1/
    target: "[[Release/flask-1.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-socketio/4.1.1/
    target: "[[Release/flask-1.1]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask-socketio/4.1.1/
    target: "[[Release/python-3.10]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask-socketio/4.1.1/
    target: "[[Release/python-3.11]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask-socketio/4.1.1/
    target: "[[Release/python-3.12]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask-socketio/4.1.1/
    target: "[[Release/python-3.13]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask-socketio/4.1.1/
    target: "[[Release/python-3.14]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask-socketio/4.1.1/
    target: "[[Release/python-3.15]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask-socketio/4.1.1/
    target: "[[Release/python-3.6]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask-socketio/4.1.1/
    target: "[[Release/python-3.7]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask-socketio/4.1.1/
    target: "[[Release/python-3.8]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask-socketio/4.1.1/
    target: "[[Release/python-3.9]]"
FAILS_WITH:
  - checked: 2026-12-02
    error: "ImportError: cannot import name 'run_with_reloader' from 'werkzeug.serving'"
    evidence: import check
    python: "3.9"
    source: data/curated/import-checks.yml
    target: "[[Release/flask-2.2]]"
  - checked: 2026-12-02
    error: "ImportError: cannot import name 'run_with_reloader' from 'werkzeug.serving'"
    evidence: import check
    python: "3.9"
    source: data/curated/import-checks.yml
    target: "[[Release/flask-2.3]]"
  - checked: 2026-12-02
    error: "ImportError: cannot import name 'run_with_reloader' from 'werkzeug.serving'"
    evidence: import check
    python: "3.9"
    source: data/curated/import-checks.yml
    target: "[[Release/flask-3.0]]"
  - checked: 2026-12-02
    error: "ImportError: cannot import name 'run_with_reloader' from 'werkzeug.serving'"
    evidence: import check
    python: "3.9"
    source: data/curated/import-checks.yml
    target: "[[Release/flask-3.1]]"
NEXT:
  - "[[Release/flask-socketio-4.2]]"
RELEASE_OF:
  - "[[Product/flask-socketio]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/flask-socketio/4.1.1/
    spec: Flask 0.10–1.1 (>=0.9)
    target: "[[Product/flask]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask-socketio/4.1.1/
    spec: Python 3.6–3.15
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Flask >=0.9, written when 1.x was the newest
    source: https://pypi.org/project/flask-socketio/4.1.1/
    target: "[[Release/flask-2.0]]"
  - declared: Flask >=0.9, written when 1.x was the newest
    source: https://pypi.org/project/flask-socketio/4.1.1/
    target: "[[Release/flask-2.1]]"
---

Flask-SocketIO 4.1, latest patch 4.1.1, released 2019-06-09.
