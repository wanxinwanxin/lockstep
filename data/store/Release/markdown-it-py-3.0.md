---
type: Release
cycle: "3.0"
latest: 3.0.0
lts: false
name: markdown-it-py-3.0
product: markdown-it-py
registry_source: https://pypi.org/project/markdown-it-py/3.0.0/
released:
  __type: date
  value: 2023-06-03
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/markdown-it-py/3.0.0/
    target: "[[Release/mdurl-0.1.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/markdown-it-py/3.0.0/
    target: "[[Release/mdurl-0.1.2]]"
  - evidence: classifier
    source: https://pypi.org/project/markdown-it-py/3.0.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/markdown-it-py/3.0.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/markdown-it-py/3.0.0/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/markdown-it-py/3.0.0/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/markdown-it-py-4.0]]"
RELEASE_OF:
  - "[[Product/markdown-it-py]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/markdown-it-py/3.0.0/
    spec: mdurl 0.1.0–0.1.2 (~=0.1)
    target: "[[Product/mdurl]]"
  - evidence: classifier
    source: https://pypi.org/project/markdown-it-py/3.0.0/
    spec: Python 3.8–3.11
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/markdown-it-py/3.0.0/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/markdown-it-py/3.0.0/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/markdown-it-py/3.0.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/markdown-it-py/3.0.0/
    target: "[[Release/python-3.15]]"
---

markdown-it-py 3.0, latest patch 3.0.0, released 2023-06-03.
