---
type: Release
cycle: "0.13"
latest: 0.13.0
lts: false
name: python-dotenv-0.13
needs:
  - typing; python_version < "3.5"
product: python-dotenv
registry_source: https://pypi.org/project/python-dotenv/0.13.0/
released:
  __type: date
  value: 2020-04-16
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/python-dotenv/0.13.0/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/python-dotenv/0.13.0/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/python-dotenv/0.13.0/
    target: "[[Release/python-3.8]]"
NEXT:
  - "[[Release/python-dotenv-0.14]]"
RELEASE_OF:
  - "[[Product/python-dotenv]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/python-dotenv/0.13.0/
    spec: Python 3.6–3.8
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/python-dotenv/0.13.0/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/python-dotenv/0.13.0/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/python-dotenv/0.13.0/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/python-dotenv/0.13.0/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/python-dotenv/0.13.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/python-dotenv/0.13.0/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/python-dotenv/0.13.0/
    target: "[[Release/python-3.9]]"
---

python-dotenv 0.13, latest patch 0.13.0, released 2020-04-16.
