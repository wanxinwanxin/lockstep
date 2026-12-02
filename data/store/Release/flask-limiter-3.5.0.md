---
type: Release
cycle: 3.5.0
latest: 3.5.0
lts: false
name: flask-limiter-3.5.0
needs:
  - limits>=2.8
  - ordered-set<5,>4
product: flask-limiter
registry_source: https://pypi.org/project/flask-limiter/3.5.0/
released:
  __type: date
  value: 2023-08-31
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/flask-limiter/3.5.0/
    target: "[[Release/flask-2.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-limiter/3.5.0/
    target: "[[Release/flask-2.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-limiter/3.5.0/
    target: "[[Release/flask-2.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-limiter/3.5.0/
    target: "[[Release/flask-2.3]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-limiter/3.5.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-limiter/3.5.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-limiter/3.5.0/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-limiter/3.5.0/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-limiter/3.5.0/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-limiter/3.5.0/
    target: "[[Release/rich-12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-limiter/3.5.0/
    target: "[[Release/rich-13.9.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-limiter/3.5.0/
    target: "[[Release/rich-13.9.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-limiter/3.5.0/
    target: "[[Release/typing-extensions-4.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-limiter/3.5.0/
    target: "[[Release/typing-extensions-4.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-limiter/3.5.0/
    target: "[[Release/typing-extensions-4.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-limiter/3.5.0/
    target: "[[Release/typing-extensions-4.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-limiter/3.5.0/
    target: "[[Release/typing-extensions-4.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-limiter/3.5.0/
    target: "[[Release/typing-extensions-4.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-limiter/3.5.0/
    target: "[[Release/typing-extensions-4.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-limiter/3.5.0/
    target: "[[Release/typing-extensions-4.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-limiter/3.5.0/
    target: "[[Release/typing-extensions-4.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-limiter/3.5.0/
    target: "[[Release/typing-extensions-4.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-limiter/3.5.0/
    target: "[[Release/typing-extensions-4.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-limiter/3.5.0/
    target: "[[Release/typing-extensions-4.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-limiter/3.5.0/
    target: "[[Release/typing-extensions-4.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-limiter/3.5.0/
    target: "[[Release/typing-extensions-4.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-limiter/3.5.0/
    target: "[[Release/typing-extensions-4.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-limiter/3.5.0/
    target: "[[Release/typing-extensions-4.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-limiter/3.5.0/
    target: "[[Release/typing-extensions-4.9]]"
NEXT:
  - "[[Release/flask-limiter-3.5.1]]"
RELEASE_OF:
  - "[[Product/flask-limiter]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/flask-limiter/3.5.0/
    spec: Flask 2.0–2.3 (>=2)
    target: "[[Product/flask]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-limiter/3.5.0/
    spec: Python 3.7–3.11
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-limiter/3.5.0/
    spec: rich 12–13.9.4 (<14,>=12)
    target: "[[Product/rich]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-limiter/3.5.0/
    spec: typing-extensions 4.0–4.16 (>=4)
    target: "[[Product/typing-extensions]]"
UNDECLARED:
  - declared: Flask >=2, written when 2.x was the newest
    source: https://pypi.org/project/flask-limiter/3.5.0/
    target: "[[Release/flask-3.0]]"
  - declared: Flask >=2, written when 2.x was the newest
    source: https://pypi.org/project/flask-limiter/3.5.0/
    target: "[[Release/flask-3.1]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/flask-limiter/3.5.0/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/flask-limiter/3.5.0/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/flask-limiter/3.5.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/flask-limiter/3.5.0/
    target: "[[Release/python-3.15]]"
---

Flask-Limiter 3.5.0, latest patch 3.5.0, released 2023-08-31.
