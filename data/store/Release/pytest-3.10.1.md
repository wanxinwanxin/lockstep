---
type: Release
cycle: 3.10.1
latest: 3.10.1
lts: false
name: pytest-3.10.1
needs:
  - atomicwrites>=1.0
  - funcsigs; python_version < "3.0"
  - more-itertools>=4.0.0
  - pathlib2>=2.2.0; python_version < "3.6"
  - py>=1.5.0
product: pytest
registry_source: https://pypi.org/project/pytest/3.10.1/
released:
  __type: date
  value: 2017-11-27
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/3.10.1/
    target: "[[Release/attrs-17]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/3.10.1/
    target: "[[Release/attrs-18]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/3.10.1/
    target: "[[Release/pluggy-0.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/3.10.1/
    target: "[[Release/pluggy-0.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/3.10.1/
    target: "[[Release/pluggy-0.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/3.10.1/
    target: "[[Release/pluggy-0.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/3.10.1/
    target: "[[Release/pluggy-0.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/3.10.1/
    target: "[[Release/pluggy-0.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/3.10.1/
    target: "[[Release/pluggy-0.9]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest/3.10.1/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest/3.10.1/
    target: "[[Release/python-3.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/3.10.1/
    target: "[[Release/six-1.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/3.10.1/
    target: "[[Release/six-1.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/3.10.1/
    target: "[[Release/six-1.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/3.10.1/
    target: "[[Release/six-1.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/3.10.1/
    target: "[[Release/six-1.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/3.10.1/
    target: "[[Release/six-1.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/3.10.1/
    target: "[[Release/six-1.17]]"
NEXT:
  - "[[Release/pytest-4]]"
RELEASE_OF:
  - "[[Product/pytest]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/3.10.1/
    spec: attrs 17–18 (>=17.4.0)
    target: "[[Product/attrs]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/3.10.1/
    spec: pluggy 0.7–0.13 (>=0.7)
    target: "[[Product/pluggy]]"
  - evidence: classifier
    source: https://pypi.org/project/pytest/3.10.1/
    spec: Python 3.6–3.7
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pytest/3.10.1/
    spec: six 1.11–1.17 (>=1.10.0)
    target: "[[Product/six]]"
UNDECLARED:
  - declared: attrs >=17.4.0, written when 18.x was the newest
    source: https://pypi.org/project/pytest/3.10.1/
    target: "[[Release/attrs-19]]"
  - declared: attrs >=17.4.0, written when 18.x was the newest
    source: https://pypi.org/project/pytest/3.10.1/
    target: "[[Release/attrs-20]]"
  - declared: attrs >=17.4.0, written when 18.x was the newest
    source: https://pypi.org/project/pytest/3.10.1/
    target: "[[Release/attrs-21]]"
  - declared: attrs >=17.4.0, written when 18.x was the newest
    source: https://pypi.org/project/pytest/3.10.1/
    target: "[[Release/attrs-22.1.0]]"
  - declared: attrs >=17.4.0, written when 18.x was the newest
    source: https://pypi.org/project/pytest/3.10.1/
    target: "[[Release/attrs-22.2.0]]"
  - declared: attrs >=17.4.0, written when 18.x was the newest
    source: https://pypi.org/project/pytest/3.10.1/
    target: "[[Release/attrs-23]]"
  - declared: attrs >=17.4.0, written when 18.x was the newest
    source: https://pypi.org/project/pytest/3.10.1/
    target: "[[Release/attrs-24.2.0]]"
  - declared: attrs >=17.4.0, written when 18.x was the newest
    source: https://pypi.org/project/pytest/3.10.1/
    target: "[[Release/attrs-24.3.0]]"
  - declared: attrs >=17.4.0, written when 18.x was the newest
    source: https://pypi.org/project/pytest/3.10.1/
    target: "[[Release/attrs-25.3.0]]"
  - declared: attrs >=17.4.0, written when 18.x was the newest
    source: https://pypi.org/project/pytest/3.10.1/
    target: "[[Release/attrs-25.4.0]]"
  - declared: attrs >=17.4.0, written when 18.x was the newest
    source: https://pypi.org/project/pytest/3.10.1/
    target: "[[Release/attrs-26]]"
  - declared: pluggy >=0.7, written when 0.x was the newest
    source: https://pypi.org/project/pytest/3.10.1/
    target: "[[Release/pluggy-1.0]]"
  - declared: pluggy >=0.7, written when 0.x was the newest
    source: https://pypi.org/project/pytest/3.10.1/
    target: "[[Release/pluggy-1.2]]"
  - declared: pluggy >=0.7, written when 0.x was the newest
    source: https://pypi.org/project/pytest/3.10.1/
    target: "[[Release/pluggy-1.3]]"
  - declared: pluggy >=0.7, written when 0.x was the newest
    source: https://pypi.org/project/pytest/3.10.1/
    target: "[[Release/pluggy-1.4]]"
  - declared: pluggy >=0.7, written when 0.x was the newest
    source: https://pypi.org/project/pytest/3.10.1/
    target: "[[Release/pluggy-1.5]]"
  - declared: pluggy >=0.7, written when 0.x was the newest
    source: https://pypi.org/project/pytest/3.10.1/
    target: "[[Release/pluggy-1.6]]"
  - declared: pluggy >=0.7, written when 0.x was the newest
    source: https://pypi.org/project/pytest/3.10.1/
    target: "[[Release/pluggy-1.7]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/pytest/3.10.1/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/pytest/3.10.1/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/pytest/3.10.1/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/pytest/3.10.1/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/pytest/3.10.1/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/pytest/3.10.1/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/pytest/3.10.1/
    target: "[[Release/python-3.8]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/pytest/3.10.1/
    target: "[[Release/python-3.9]]"
---

pytest 3.10.1, latest patch 3.10.1, released 2017-11-27.
