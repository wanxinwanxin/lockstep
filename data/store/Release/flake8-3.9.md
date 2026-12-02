---
type: Release
cycle: "3.9"
latest: 3.9.2
lts: false
name: flake8-3.9
needs:
  - configparser; python_version < "3.2"
  - enum34; python_version < "3.4"
  - functools32; python_version < "3.2"
  - mccabe<0.7.0,>=0.6.0
  - pycodestyle<2.8.0,>=2.7.0
  - pyflakes<2.4.0,>=2.3.0
  - typing; python_version < "3.5"
product: flake8
registry_source: https://pypi.org/project/flake8/3.9.2/
released:
  __type: date
  value: 2021-03-14
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/flake8/3.9.2/
    target: "[[Release/importlib-metadata-0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flake8/3.9.2/
    target: "[[Release/importlib-metadata-1.0.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flake8/3.9.2/
    target: "[[Release/importlib-metadata-1.1.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flake8/3.9.2/
    target: "[[Release/importlib-metadata-1.7.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flake8/3.9.2/
    target: "[[Release/importlib-metadata-2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flake8/3.9.2/
    target: "[[Release/importlib-metadata-3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flake8/3.9.2/
    target: "[[Release/importlib-metadata-4.13.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flake8/3.9.2/
    target: "[[Release/importlib-metadata-4.8.3]]"
  - evidence: classifier
    source: https://pypi.org/project/flake8/3.9.2/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/flake8/3.9.2/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/flake8/3.9.2/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/flake8/3.9.2/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/flake8-4.0]]"
RELEASE_OF:
  - "[[Product/flake8]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/flake8/3.9.2/
    spec: importlib-metadata 0–4.13.0 (any)
    target: "[[Product/importlib-metadata]]"
  - evidence: classifier
    source: https://pypi.org/project/flake8/3.9.2/
    spec: Python 3.6–3.9
    target: "[[Product/python]]"
UNDECLARED:
  - declared: importlib-metadata any, written when 4.x was the newest
    source: https://pypi.org/project/flake8/3.9.2/
    target: "[[Release/importlib-metadata-10]]"
  - declared: importlib-metadata any, written when 4.x was the newest
    source: https://pypi.org/project/flake8/3.9.2/
    target: "[[Release/importlib-metadata-5]]"
  - declared: importlib-metadata any, written when 4.x was the newest
    source: https://pypi.org/project/flake8/3.9.2/
    target: "[[Release/importlib-metadata-6.11.0]]"
  - declared: importlib-metadata any, written when 4.x was the newest
    source: https://pypi.org/project/flake8/3.9.2/
    target: "[[Release/importlib-metadata-6.7.0]]"
  - declared: importlib-metadata any, written when 4.x was the newest
    source: https://pypi.org/project/flake8/3.9.2/
    target: "[[Release/importlib-metadata-7]]"
  - declared: importlib-metadata any, written when 4.x was the newest
    source: https://pypi.org/project/flake8/3.9.2/
    target: "[[Release/importlib-metadata-8.5.0]]"
  - declared: importlib-metadata any, written when 4.x was the newest
    source: https://pypi.org/project/flake8/3.9.2/
    target: "[[Release/importlib-metadata-8.7.1]]"
  - declared: importlib-metadata any, written when 4.x was the newest
    source: https://pypi.org/project/flake8/3.9.2/
    target: "[[Release/importlib-metadata-8.9.0]]"
  - declared: importlib-metadata any, written when 4.x was the newest
    source: https://pypi.org/project/flake8/3.9.2/
    target: "[[Release/importlib-metadata-9.0.1]]"
  - declared: importlib-metadata any, written when 4.x was the newest
    source: https://pypi.org/project/flake8/3.9.2/
    target: "[[Release/importlib-metadata-9.1.0]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/flake8/3.9.2/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/flake8/3.9.2/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/flake8/3.9.2/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/flake8/3.9.2/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/flake8/3.9.2/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/flake8/3.9.2/
    target: "[[Release/python-3.15]]"
---

flake8 3.9, latest patch 3.9.2, released 2021-03-14.
