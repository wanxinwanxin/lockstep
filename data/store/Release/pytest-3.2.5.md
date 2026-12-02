---
type: Release
cycle: 3.2.5
latest: 3.2.5
lts: false
name: pytest-3.2.5
needs:
  - argparse; python_version == "2.6"
  - ordereddict; python_version == "2.6"
  - py>=1.4.33
product: pytest
registry_source: https://pypi.org/project/pytest/3.2.5/
released:
  __type: date
  value: 2016-08-19
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/pytest/3.2.5/
    target: "[[Release/python-3.6]]"
NEXT:
  - "[[Release/pytest-3.10.1]]"
RELEASE_OF:
  - "[[Product/pytest]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/pytest/3.2.5/
    spec: Python 3.6
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/pytest/3.2.5/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/pytest/3.2.5/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/pytest/3.2.5/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/pytest/3.2.5/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/pytest/3.2.5/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/pytest/3.2.5/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/pytest/3.2.5/
    target: "[[Release/python-3.7]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/pytest/3.2.5/
    target: "[[Release/python-3.8]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/pytest/3.2.5/
    target: "[[Release/python-3.9]]"
---

pytest 3.2.5, latest patch 3.2.5, released 2016-08-19.
