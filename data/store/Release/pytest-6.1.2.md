---
type: Release
cycle: 6.1.2
latest: 6.1.2
lts: false
name: pytest-6.1.2
needs:
  - pathlib2>=2.2.0; python_version < "3.6"
  - py>=1.8.2
product: pytest
registry_source: https://pypi.org/project/pytest/6.1.2/
released:
  __type: date
  value: 2020-07-28
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/6.1.2/
    target: "[[Release/attrs-17]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/6.1.2/
    target: "[[Release/attrs-18]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/6.1.2/
    target: "[[Release/attrs-19]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/6.1.2/
    target: "[[Release/attrs-20]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/6.1.2/
    target: "[[Release/importlib-metadata-0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/6.1.2/
    target: "[[Release/importlib-metadata-1.0.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/6.1.2/
    target: "[[Release/importlib-metadata-1.1.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/6.1.2/
    target: "[[Release/importlib-metadata-1.7.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/6.1.2/
    target: "[[Release/importlib-metadata-2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/6.1.2/
    target: "[[Release/iniconfig-1.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/6.1.2/
    target: "[[Release/iniconfig-1.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/6.1.2/
    target: "[[Release/packaging-16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/6.1.2/
    target: "[[Release/packaging-17]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/6.1.2/
    target: "[[Release/packaging-18]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/6.1.2/
    target: "[[Release/packaging-19]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/6.1.2/
    target: "[[Release/packaging-20]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/6.1.2/
    target: "[[Release/pluggy-0.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/6.1.2/
    target: "[[Release/pluggy-0.13]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest/6.1.2/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest/6.1.2/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest/6.1.2/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest/6.1.2/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/pytest-6.2.5]]"
RELEASE_OF:
  - "[[Product/pytest]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/6.1.2/
    spec: attrs 17–20 (>=17.4.0)
    target: "[[Product/attrs]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/6.1.2/
    spec: importlib-metadata 0–2 (>=0.12)
    target: "[[Product/importlib-metadata]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/6.1.2/
    spec: iniconfig 1.0–1.1 (any)
    target: "[[Product/iniconfig]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/6.1.2/
    spec: packaging 16–20 (any)
    target: "[[Product/packaging]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/6.1.2/
    spec: pluggy 0.12–0.13 (<1.0,>=0.12)
    target: "[[Product/pluggy]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest/6.1.2/
    spec: Python 3.6–3.9
    target: "[[Product/python]]"
UNDECLARED:
  - declared: attrs >=17.4.0, written when 20.x was the newest
    source: https://pypi.org/project/pytest/6.1.2/
    target: "[[Release/attrs-21]]"
  - declared: attrs >=17.4.0, written when 20.x was the newest
    source: https://pypi.org/project/pytest/6.1.2/
    target: "[[Release/attrs-22.1.0]]"
  - declared: attrs >=17.4.0, written when 20.x was the newest
    source: https://pypi.org/project/pytest/6.1.2/
    target: "[[Release/attrs-22.2.0]]"
  - declared: attrs >=17.4.0, written when 20.x was the newest
    source: https://pypi.org/project/pytest/6.1.2/
    target: "[[Release/attrs-23]]"
  - declared: attrs >=17.4.0, written when 20.x was the newest
    source: https://pypi.org/project/pytest/6.1.2/
    target: "[[Release/attrs-24.2.0]]"
  - declared: attrs >=17.4.0, written when 20.x was the newest
    source: https://pypi.org/project/pytest/6.1.2/
    target: "[[Release/attrs-24.3.0]]"
  - declared: attrs >=17.4.0, written when 20.x was the newest
    source: https://pypi.org/project/pytest/6.1.2/
    target: "[[Release/attrs-25.3.0]]"
  - declared: attrs >=17.4.0, written when 20.x was the newest
    source: https://pypi.org/project/pytest/6.1.2/
    target: "[[Release/attrs-25.4.0]]"
  - declared: attrs >=17.4.0, written when 20.x was the newest
    source: https://pypi.org/project/pytest/6.1.2/
    target: "[[Release/attrs-26]]"
  - declared: importlib-metadata >=0.12, written when 2.x was the newest
    source: https://pypi.org/project/pytest/6.1.2/
    target: "[[Release/importlib-metadata-10]]"
  - declared: importlib-metadata >=0.12, written when 2.x was the newest
    source: https://pypi.org/project/pytest/6.1.2/
    target: "[[Release/importlib-metadata-3]]"
  - declared: importlib-metadata >=0.12, written when 2.x was the newest
    source: https://pypi.org/project/pytest/6.1.2/
    target: "[[Release/importlib-metadata-4.13.0]]"
  - declared: importlib-metadata >=0.12, written when 2.x was the newest
    source: https://pypi.org/project/pytest/6.1.2/
    target: "[[Release/importlib-metadata-4.8.3]]"
  - declared: importlib-metadata >=0.12, written when 2.x was the newest
    source: https://pypi.org/project/pytest/6.1.2/
    target: "[[Release/importlib-metadata-5]]"
  - declared: importlib-metadata >=0.12, written when 2.x was the newest
    source: https://pypi.org/project/pytest/6.1.2/
    target: "[[Release/importlib-metadata-6.11.0]]"
  - declared: importlib-metadata >=0.12, written when 2.x was the newest
    source: https://pypi.org/project/pytest/6.1.2/
    target: "[[Release/importlib-metadata-6.7.0]]"
  - declared: importlib-metadata >=0.12, written when 2.x was the newest
    source: https://pypi.org/project/pytest/6.1.2/
    target: "[[Release/importlib-metadata-7]]"
  - declared: importlib-metadata >=0.12, written when 2.x was the newest
    source: https://pypi.org/project/pytest/6.1.2/
    target: "[[Release/importlib-metadata-8.5.0]]"
  - declared: importlib-metadata >=0.12, written when 2.x was the newest
    source: https://pypi.org/project/pytest/6.1.2/
    target: "[[Release/importlib-metadata-8.7.1]]"
  - declared: importlib-metadata >=0.12, written when 2.x was the newest
    source: https://pypi.org/project/pytest/6.1.2/
    target: "[[Release/importlib-metadata-8.9.0]]"
  - declared: importlib-metadata >=0.12, written when 2.x was the newest
    source: https://pypi.org/project/pytest/6.1.2/
    target: "[[Release/importlib-metadata-9.0.1]]"
  - declared: importlib-metadata >=0.12, written when 2.x was the newest
    source: https://pypi.org/project/pytest/6.1.2/
    target: "[[Release/importlib-metadata-9.1.0]]"
  - declared: iniconfig any, written when 1.x was the newest
    source: https://pypi.org/project/pytest/6.1.2/
    target: "[[Release/iniconfig-2.0]]"
  - declared: iniconfig any, written when 1.x was the newest
    source: https://pypi.org/project/pytest/6.1.2/
    target: "[[Release/iniconfig-2.1]]"
  - declared: iniconfig any, written when 1.x was the newest
    source: https://pypi.org/project/pytest/6.1.2/
    target: "[[Release/iniconfig-2.2]]"
  - declared: iniconfig any, written when 1.x was the newest
    source: https://pypi.org/project/pytest/6.1.2/
    target: "[[Release/iniconfig-2.3]]"
  - declared: packaging any, written when 20.x was the newest
    source: https://pypi.org/project/pytest/6.1.2/
    target: "[[Release/packaging-21]]"
  - declared: packaging any, written when 20.x was the newest
    source: https://pypi.org/project/pytest/6.1.2/
    target: "[[Release/packaging-22]]"
  - declared: packaging any, written when 20.x was the newest
    source: https://pypi.org/project/pytest/6.1.2/
    target: "[[Release/packaging-23]]"
  - declared: packaging any, written when 20.x was the newest
    source: https://pypi.org/project/pytest/6.1.2/
    target: "[[Release/packaging-24.0]]"
  - declared: packaging any, written when 20.x was the newest
    source: https://pypi.org/project/pytest/6.1.2/
    target: "[[Release/packaging-24.2]]"
  - declared: packaging any, written when 20.x was the newest
    source: https://pypi.org/project/pytest/6.1.2/
    target: "[[Release/packaging-25]]"
  - declared: packaging any, written when 20.x was the newest
    source: https://pypi.org/project/pytest/6.1.2/
    target: "[[Release/packaging-26.2]]"
  - declared: packaging any, written when 20.x was the newest
    source: https://pypi.org/project/pytest/6.1.2/
    target: "[[Release/packaging-26.3]]"
  - declared: packaging any, written when 20.x was the newest
    source: https://pypi.org/project/pytest/6.1.2/
    target: "[[Release/packaging-26.4]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/pytest/6.1.2/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/pytest/6.1.2/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/pytest/6.1.2/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/pytest/6.1.2/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/pytest/6.1.2/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/pytest/6.1.2/
    target: "[[Release/python-3.15]]"
---

pytest 6.1.2, latest patch 6.1.2, released 2020-07-28.
