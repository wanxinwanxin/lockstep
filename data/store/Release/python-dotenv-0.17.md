---
type: Release
cycle: "0.17"
latest: 0.17.1
lts: false
name: python-dotenv-0.17
needs:
  - typing; python_version < "3.5"
product: python-dotenv
registry_source: https://pypi.org/project/python-dotenv/0.17.1/
released:
  __type: date
  value: 2021-04-02
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/python-dotenv/0.17.1/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/python-dotenv/0.17.1/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/python-dotenv/0.17.1/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/python-dotenv/0.17.1/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/python-dotenv-0.18]]"
RELEASE_OF:
  - "[[Product/python-dotenv]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/python-dotenv/0.17.1/
    spec: Python 3.6–3.9
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.5, 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/python-dotenv/0.17.1/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/python-dotenv/0.17.1/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/python-dotenv/0.17.1/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/python-dotenv/0.17.1/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/python-dotenv/0.17.1/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/python-dotenv/0.17.1/
    target: "[[Release/python-3.15]]"
---

python-dotenv 0.17, latest patch 0.17.1, released 2021-04-02.
