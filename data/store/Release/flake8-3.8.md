---
type: Release
cycle: "3.8"
latest: 3.8.4
lts: false
name: flake8-3.8
needs:
  - configparser; python_version < "3.2"
  - enum34; python_version < "3.4"
  - functools32; python_version < "3.2"
  - mccabe<0.7.0,>=0.6.0
  - pycodestyle<2.7.0,>=2.6.0a1
  - pyflakes<2.3.0,>=2.2.0
  - typing; python_version < "3.5"
product: flake8
registry_source: https://pypi.org/project/flake8/3.8.4/
released:
  __type: date
  value: 2020-05-11
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/flake8/3.8.4/
    target: "[[Release/importlib-metadata-0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flake8/3.8.4/
    target: "[[Release/importlib-metadata-1.0.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flake8/3.8.4/
    target: "[[Release/importlib-metadata-1.1.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flake8/3.8.4/
    target: "[[Release/importlib-metadata-1.7.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flake8/3.8.4/
    target: "[[Release/importlib-metadata-2]]"
  - evidence: classifier
    source: https://pypi.org/project/flake8/3.8.4/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/flake8/3.8.4/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/flake8/3.8.4/
    target: "[[Release/python-3.8]]"
NEXT:
  - "[[Release/flake8-3.9]]"
RELEASE_OF:
  - "[[Product/flake8]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/flake8/3.8.4/
    spec: importlib-metadata 0–2 (any)
    target: "[[Product/importlib-metadata]]"
  - evidence: classifier
    source: https://pypi.org/project/flake8/3.8.4/
    spec: Python 3.6–3.8
    target: "[[Product/python]]"
UNDECLARED:
  - declared: importlib-metadata any, written when 2.x was the newest
    source: https://pypi.org/project/flake8/3.8.4/
    target: "[[Release/importlib-metadata-10]]"
  - declared: importlib-metadata any, written when 2.x was the newest
    source: https://pypi.org/project/flake8/3.8.4/
    target: "[[Release/importlib-metadata-3]]"
  - declared: importlib-metadata any, written when 2.x was the newest
    source: https://pypi.org/project/flake8/3.8.4/
    target: "[[Release/importlib-metadata-4.13.0]]"
  - declared: importlib-metadata any, written when 2.x was the newest
    source: https://pypi.org/project/flake8/3.8.4/
    target: "[[Release/importlib-metadata-4.8.3]]"
  - declared: importlib-metadata any, written when 2.x was the newest
    source: https://pypi.org/project/flake8/3.8.4/
    target: "[[Release/importlib-metadata-5]]"
  - declared: importlib-metadata any, written when 2.x was the newest
    source: https://pypi.org/project/flake8/3.8.4/
    target: "[[Release/importlib-metadata-6.11.0]]"
  - declared: importlib-metadata any, written when 2.x was the newest
    source: https://pypi.org/project/flake8/3.8.4/
    target: "[[Release/importlib-metadata-6.7.0]]"
  - declared: importlib-metadata any, written when 2.x was the newest
    source: https://pypi.org/project/flake8/3.8.4/
    target: "[[Release/importlib-metadata-7]]"
  - declared: importlib-metadata any, written when 2.x was the newest
    source: https://pypi.org/project/flake8/3.8.4/
    target: "[[Release/importlib-metadata-8.5.0]]"
  - declared: importlib-metadata any, written when 2.x was the newest
    source: https://pypi.org/project/flake8/3.8.4/
    target: "[[Release/importlib-metadata-8.7.1]]"
  - declared: importlib-metadata any, written when 2.x was the newest
    source: https://pypi.org/project/flake8/3.8.4/
    target: "[[Release/importlib-metadata-8.9.0]]"
  - declared: importlib-metadata any, written when 2.x was the newest
    source: https://pypi.org/project/flake8/3.8.4/
    target: "[[Release/importlib-metadata-9.0.1]]"
  - declared: importlib-metadata any, written when 2.x was the newest
    source: https://pypi.org/project/flake8/3.8.4/
    target: "[[Release/importlib-metadata-9.1.0]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/flake8/3.8.4/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/flake8/3.8.4/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/flake8/3.8.4/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/flake8/3.8.4/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/flake8/3.8.4/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/flake8/3.8.4/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/flake8/3.8.4/
    target: "[[Release/python-3.9]]"
---

flake8 3.8, latest patch 3.8.4, released 2020-05-11.
