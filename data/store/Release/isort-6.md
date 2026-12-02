---
type: Release
cycle: "6"
latest: 6.1.0
lts: false
name: isort-6
product: isort
registry_source: https://pypi.org/project/isort/6.1.0/
released:
  __type: date
  value: 2025-01-27
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/isort/6.1.0/
    target: "[[Release/importlib-metadata-4.13.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/isort/6.1.0/
    target: "[[Release/importlib-metadata-4.8.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/isort/6.1.0/
    target: "[[Release/importlib-metadata-5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/isort/6.1.0/
    target: "[[Release/importlib-metadata-6.11.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/isort/6.1.0/
    target: "[[Release/importlib-metadata-6.7.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/isort/6.1.0/
    target: "[[Release/importlib-metadata-7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/isort/6.1.0/
    target: "[[Release/importlib-metadata-8.5.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/isort/6.1.0/
    target: "[[Release/importlib-metadata-8.7.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/isort/6.1.0/
    target: "[[Release/importlib-metadata-8.9.0]]"
  - evidence: classifier
    source: https://pypi.org/project/isort/6.1.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/isort/6.1.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/isort/6.1.0/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/isort/6.1.0/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/isort/6.1.0/
    target: "[[Release/python-3.14]]"
  - evidence: classifier
    source: https://pypi.org/project/isort/6.1.0/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/isort-7]]"
RELEASE_OF:
  - "[[Product/isort]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/isort/6.1.0/
    spec: importlib-metadata 4.8.3–8.9.0 (>=4.6.0)
    target: "[[Product/importlib-metadata]]"
  - evidence: classifier
    source: https://pypi.org/project/isort/6.1.0/
    spec: Python 3.9–3.14
    target: "[[Product/python]]"
UNDECLARED:
  - declared: importlib-metadata >=4.6.0, written when 8.x was the newest
    source: https://pypi.org/project/isort/6.1.0/
    target: "[[Release/importlib-metadata-10]]"
  - declared: importlib-metadata >=4.6.0, written when 8.x was the newest
    source: https://pypi.org/project/isort/6.1.0/
    target: "[[Release/importlib-metadata-9.0.1]]"
  - declared: importlib-metadata >=4.6.0, written when 8.x was the newest
    source: https://pypi.org/project/isort/6.1.0/
    target: "[[Release/importlib-metadata-9.1.0]]"
  - declared: Python 3.9, 3.10, 3.11, 3.12, 3.13, 3.14
    source: https://pypi.org/project/isort/6.1.0/
    target: "[[Release/python-3.15]]"
---

isort 6, latest patch 6.1.0, released 2025-01-27.
