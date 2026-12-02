---
type: Release
cycle: "0.15"
latest: 0.15.0
lts: false
name: python-dotenv-0.15
needs:
  - typing; python_version < "3.5"
product: python-dotenv
registry_source: https://pypi.org/project/python-dotenv/0.15.0/
released:
  __type: date
  value: 2020-10-28
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/python-dotenv/0.15.0/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/python-dotenv/0.15.0/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/python-dotenv/0.15.0/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/python-dotenv/0.15.0/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/python-dotenv-0.16]]"
RELEASE_OF:
  - "[[Product/python-dotenv]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/python-dotenv/0.15.0/
    spec: Python 3.6–3.9
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.5, 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/python-dotenv/0.15.0/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/python-dotenv/0.15.0/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/python-dotenv/0.15.0/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/python-dotenv/0.15.0/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/python-dotenv/0.15.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/python-dotenv/0.15.0/
    target: "[[Release/python-3.15]]"
---

python-dotenv 0.15, latest patch 0.15.0, released 2020-10-28.
