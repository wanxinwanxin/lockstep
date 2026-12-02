---
type: Release
cycle: "2.1"
latest: 2.1.3
lts: false
name: flask-2.1
product: flask
registry_source: https://pypi.org/project/flask/2.1.3/
released:
  __type: date
  value: 2022-03-28
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/flask/2.1.3/
    target: "[[Release/click-8.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask/2.1.3/
    target: "[[Release/click-8.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask/2.1.3/
    target: "[[Release/click-8.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask/2.1.3/
    target: "[[Release/click-8.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask/2.1.3/
    target: "[[Release/click-8.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask/2.1.3/
    target: "[[Release/click-8.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask/2.1.3/
    target: "[[Release/importlib-metadata-3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask/2.1.3/
    target: "[[Release/importlib-metadata-4.13.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask/2.1.3/
    target: "[[Release/importlib-metadata-4.8.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask/2.1.3/
    target: "[[Release/itsdangerous-2.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask/2.1.3/
    target: "[[Release/itsdangerous-2.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask/2.1.3/
    target: "[[Release/itsdangerous-2.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask/2.1.3/
    target: "[[Release/jinja2-3.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask/2.1.3/
    target: "[[Release/jinja2-3.1]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask/2.1.3/
    target: "[[Release/python-3.10]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask/2.1.3/
    target: "[[Release/python-3.11]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask/2.1.3/
    target: "[[Release/python-3.12]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask/2.1.3/
    target: "[[Release/python-3.13]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask/2.1.3/
    target: "[[Release/python-3.14]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask/2.1.3/
    target: "[[Release/python-3.15]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask/2.1.3/
    target: "[[Release/python-3.7]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask/2.1.3/
    target: "[[Release/python-3.8]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask/2.1.3/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask/2.1.3/
    target: "[[Release/werkzeug-2.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask/2.1.3/
    target: "[[Release/werkzeug-2.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask/2.1.3/
    target: "[[Release/werkzeug-2.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask/2.1.3/
    target: "[[Release/werkzeug-2.3]]"
FAILS_WITH:
  - checked: 2026-12-02
    error: "ImportError: cannot import name 'url_quote' from 'werkzeug.urls'"
    evidence: import check
    python: "3.9"
    source: data/curated/import-checks.yml
    target: "[[Release/werkzeug-3.0]]"
  - checked: 2026-12-02
    error: "ImportError: cannot import name 'url_quote' from 'werkzeug.urls'"
    evidence: import check
    python: "3.9"
    source: data/curated/import-checks.yml
    target: "[[Release/werkzeug-3.1]]"
NEXT:
  - "[[Release/flask-2.2]]"
RELEASE_OF:
  - "[[Product/flask]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/flask/2.1.3/
    spec: click 8.0–8.5 (>=8.0)
    target: "[[Product/click]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask/2.1.3/
    spec: importlib-metadata 3–4.13.0 (>=3.6.0)
    target: "[[Product/importlib-metadata]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask/2.1.3/
    spec: itsdangerous 2.0–2.2 (>=2.0)
    target: "[[Product/itsdangerous]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask/2.1.3/
    spec: Jinja2 3.0–3.1 (>=3.0)
    target: "[[Product/jinja2]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask/2.1.3/
    spec: Python 3.7–3.15
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask/2.1.3/
    spec: Werkzeug 2.0–2.3 (>=2.0)
    target: "[[Product/werkzeug]]"
UNDECLARED:
  - declared: importlib-metadata >=3.6.0, written when 4.x was the newest
    source: https://pypi.org/project/flask/2.1.3/
    target: "[[Release/importlib-metadata-10]]"
  - declared: importlib-metadata >=3.6.0, written when 4.x was the newest
    source: https://pypi.org/project/flask/2.1.3/
    target: "[[Release/importlib-metadata-5]]"
  - declared: importlib-metadata >=3.6.0, written when 4.x was the newest
    source: https://pypi.org/project/flask/2.1.3/
    target: "[[Release/importlib-metadata-6.11.0]]"
  - declared: importlib-metadata >=3.6.0, written when 4.x was the newest
    source: https://pypi.org/project/flask/2.1.3/
    target: "[[Release/importlib-metadata-6.7.0]]"
  - declared: importlib-metadata >=3.6.0, written when 4.x was the newest
    source: https://pypi.org/project/flask/2.1.3/
    target: "[[Release/importlib-metadata-7]]"
  - declared: importlib-metadata >=3.6.0, written when 4.x was the newest
    source: https://pypi.org/project/flask/2.1.3/
    target: "[[Release/importlib-metadata-8.5.0]]"
  - declared: importlib-metadata >=3.6.0, written when 4.x was the newest
    source: https://pypi.org/project/flask/2.1.3/
    target: "[[Release/importlib-metadata-8.7.1]]"
  - declared: importlib-metadata >=3.6.0, written when 4.x was the newest
    source: https://pypi.org/project/flask/2.1.3/
    target: "[[Release/importlib-metadata-8.9.0]]"
  - declared: importlib-metadata >=3.6.0, written when 4.x was the newest
    source: https://pypi.org/project/flask/2.1.3/
    target: "[[Release/importlib-metadata-9.0.1]]"
  - declared: importlib-metadata >=3.6.0, written when 4.x was the newest
    source: https://pypi.org/project/flask/2.1.3/
    target: "[[Release/importlib-metadata-9.1.0]]"
---

Flask 2.1, latest patch 2.1.3, released 2022-03-28.
