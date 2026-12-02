---
type: Release
cycle: "0.6"
latest: 0.6.2
lts: false
name: markdown-it-py-0.6
needs:
  - mdit-py-plugins~=0.2.1
product: markdown-it-py
registry_source: https://pypi.org/project/markdown-it-py/0.6.2/
released:
  __type: date
  value: 2020-12-15
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/markdown-it-py/0.6.2/
    target: "[[Release/attrs-19]]"
  - evidence: requires_dist
    source: https://pypi.org/project/markdown-it-py/0.6.2/
    target: "[[Release/attrs-20]]"
  - evidence: classifier
    source: https://pypi.org/project/markdown-it-py/0.6.2/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/markdown-it-py/0.6.2/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/markdown-it-py/0.6.2/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/markdown-it-py/0.6.2/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/markdown-it-py-1.0]]"
RELEASE_OF:
  - "[[Product/markdown-it-py]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/markdown-it-py/0.6.2/
    spec: attrs 19–20 (<21,>=19)
    target: "[[Product/attrs]]"
  - evidence: classifier
    source: https://pypi.org/project/markdown-it-py/0.6.2/
    spec: Python 3.6–3.9
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/markdown-it-py/0.6.2/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/markdown-it-py/0.6.2/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/markdown-it-py/0.6.2/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/markdown-it-py/0.6.2/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/markdown-it-py/0.6.2/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/markdown-it-py/0.6.2/
    target: "[[Release/python-3.15]]"
---

markdown-it-py 0.6, latest patch 0.6.2, released 2020-12-15.
