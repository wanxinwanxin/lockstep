---
type: Release
cycle: "4.2"
latest: 4.2.0
lts: false
name: markdown-it-py-4.2
product: markdown-it-py
registry_source: https://pypi.org/project/markdown-it-py/4.2.0/
released:
  __type: date
  value: 2026-05-07
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/markdown-it-py/4.2.0/
    target: "[[Release/mdurl-0.1.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/markdown-it-py/4.2.0/
    target: "[[Release/mdurl-0.1.2]]"
  - evidence: classifier
    source: https://pypi.org/project/markdown-it-py/4.2.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/markdown-it-py/4.2.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/markdown-it-py/4.2.0/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/markdown-it-py/4.2.0/
    target: "[[Release/python-3.13]]"
NEXT:
  - "[[Release/markdown-it-py-4.3]]"
RELEASE_OF:
  - "[[Product/markdown-it-py]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/markdown-it-py/4.2.0/
    spec: mdurl 0.1.0–0.1.2 (~=0.1)
    target: "[[Product/mdurl]]"
  - evidence: classifier
    source: https://pypi.org/project/markdown-it-py/4.2.0/
    spec: Python 3.10–3.13
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/markdown-it-py/4.2.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/markdown-it-py/4.2.0/
    target: "[[Release/python-3.15]]"
---

markdown-it-py 4.2, latest patch 4.2.0, released 2026-05-07.
