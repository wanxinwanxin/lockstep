---
type: Release
cycle: "2.5"
latest: 2.5.1
lts: false
name: flask-limiter-2.5
needs:
  - limits>=2.3
product: flask-limiter
registry_source: https://pypi.org/project/flask-limiter/2.5.1/
released:
  __type: date
  value: 2022-07-08
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/flask-limiter/2.5.1/
    target: "[[Release/flask-2.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-limiter/2.5.1/
    target: "[[Release/flask-2.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-limiter/2.5.1/
    target: "[[Release/flask-2.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-limiter/2.5.1/
    target: "[[Release/flask-2.3]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-limiter/2.5.1/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-limiter/2.5.1/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-limiter/2.5.1/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-limiter/2.5.1/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-limiter/2.5.1/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-limiter/2.5.1/
    target: "[[Release/rich-12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-limiter/2.5.1/
    target: "[[Release/typing-extensions-3.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-limiter/2.5.1/
    target: "[[Release/typing-extensions-3.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-limiter/2.5.1/
    target: "[[Release/typing-extensions-3.7.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-limiter/2.5.1/
    target: "[[Release/typing-extensions-3.7.4.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-limiter/2.5.1/
    target: "[[Release/typing-extensions-4.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-limiter/2.5.1/
    target: "[[Release/typing-extensions-4.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-limiter/2.5.1/
    target: "[[Release/typing-extensions-4.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-limiter/2.5.1/
    target: "[[Release/typing-extensions-4.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-limiter/2.5.1/
    target: "[[Release/typing-extensions-4.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-limiter/2.5.1/
    target: "[[Release/typing-extensions-4.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-limiter/2.5.1/
    target: "[[Release/typing-extensions-4.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-limiter/2.5.1/
    target: "[[Release/typing-extensions-4.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-limiter/2.5.1/
    target: "[[Release/typing-extensions-4.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-limiter/2.5.1/
    target: "[[Release/typing-extensions-4.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-limiter/2.5.1/
    target: "[[Release/typing-extensions-4.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-limiter/2.5.1/
    target: "[[Release/typing-extensions-4.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-limiter/2.5.1/
    target: "[[Release/typing-extensions-4.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-limiter/2.5.1/
    target: "[[Release/typing-extensions-4.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-limiter/2.5.1/
    target: "[[Release/typing-extensions-4.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-limiter/2.5.1/
    target: "[[Release/typing-extensions-4.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-limiter/2.5.1/
    target: "[[Release/typing-extensions-4.9]]"
NEXT:
  - "[[Release/flask-limiter-2.6]]"
RELEASE_OF:
  - "[[Product/flask-limiter]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/flask-limiter/2.5.1/
    spec: Flask 2.0–2.3 (>=2)
    target: "[[Product/flask]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-limiter/2.5.1/
    spec: Python 3.7–3.11
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-limiter/2.5.1/
    spec: rich 12 (<13,>=12)
    target: "[[Product/rich]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-limiter/2.5.1/
    spec: typing-extensions 3.6–4.16 (any)
    target: "[[Product/typing-extensions]]"
UNDECLARED:
  - declared: Flask >=2, written when 2.x was the newest
    source: https://pypi.org/project/flask-limiter/2.5.1/
    target: "[[Release/flask-3.0]]"
  - declared: Flask >=2, written when 2.x was the newest
    source: https://pypi.org/project/flask-limiter/2.5.1/
    target: "[[Release/flask-3.1]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/flask-limiter/2.5.1/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/flask-limiter/2.5.1/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/flask-limiter/2.5.1/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/flask-limiter/2.5.1/
    target: "[[Release/python-3.15]]"
---

Flask-Limiter 2.5, latest patch 2.5.1, released 2022-07-08.
