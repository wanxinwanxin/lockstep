---
type: Release
cycle: "4.64"
latest: 4.64.1
lts: false
name: tqdm-4.64
needs:
  - importlib-resources; python_version < "3.7"
product: tqdm
registry_source: https://pypi.org/project/tqdm/4.64.1/
released:
  __type: date
  value: 2022-04-04
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/tqdm/4.64.1/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/tqdm/4.64.1/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/tqdm/4.64.1/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/tqdm/4.64.1/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/tqdm/4.64.1/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/tqdm-4.65]]"
RELEASE_OF:
  - "[[Product/tqdm]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/tqdm/4.64.1/
    spec: Python 3.6–3.10
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.5, 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/tqdm/4.64.1/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/tqdm/4.64.1/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/tqdm/4.64.1/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/tqdm/4.64.1/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/tqdm/4.64.1/
    target: "[[Release/python-3.15]]"
---

tqdm 4.64, latest patch 4.64.1, released 2022-04-04.
