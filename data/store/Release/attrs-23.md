---
type: Release
cycle: "23"
latest: 23.2.0
lts: false
name: attrs-23
product: attrs
registry_source: https://pypi.org/project/attrs/23.2.0/
released:
  __type: date
  value: 2023-04-16
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/attrs/23.2.0/
    target: "[[Release/importlib-metadata-0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/attrs/23.2.0/
    target: "[[Release/importlib-metadata-1.0.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/attrs/23.2.0/
    target: "[[Release/importlib-metadata-1.1.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/attrs/23.2.0/
    target: "[[Release/importlib-metadata-1.7.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/attrs/23.2.0/
    target: "[[Release/importlib-metadata-2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/attrs/23.2.0/
    target: "[[Release/importlib-metadata-3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/attrs/23.2.0/
    target: "[[Release/importlib-metadata-4.13.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/attrs/23.2.0/
    target: "[[Release/importlib-metadata-4.8.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/attrs/23.2.0/
    target: "[[Release/importlib-metadata-5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/attrs/23.2.0/
    target: "[[Release/importlib-metadata-6.11.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/attrs/23.2.0/
    target: "[[Release/importlib-metadata-6.7.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/attrs/23.2.0/
    target: "[[Release/importlib-metadata-7]]"
  - evidence: classifier
    source: https://pypi.org/project/attrs/23.2.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/attrs/23.2.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/attrs/23.2.0/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/attrs/23.2.0/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/attrs/23.2.0/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/attrs/23.2.0/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/attrs-24.2.0]]"
RELEASE_OF:
  - "[[Product/attrs]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/attrs/23.2.0/
    spec: importlib-metadata 0–7 (any)
    target: "[[Product/importlib-metadata]]"
  - evidence: classifier
    source: https://pypi.org/project/attrs/23.2.0/
    spec: Python 3.7–3.12
    target: "[[Product/python]]"
UNDECLARED:
  - declared: importlib-metadata any, written when 7.x was the newest
    source: https://pypi.org/project/attrs/23.2.0/
    target: "[[Release/importlib-metadata-10]]"
  - declared: importlib-metadata any, written when 7.x was the newest
    source: https://pypi.org/project/attrs/23.2.0/
    target: "[[Release/importlib-metadata-8.5.0]]"
  - declared: importlib-metadata any, written when 7.x was the newest
    source: https://pypi.org/project/attrs/23.2.0/
    target: "[[Release/importlib-metadata-8.7.1]]"
  - declared: importlib-metadata any, written when 7.x was the newest
    source: https://pypi.org/project/attrs/23.2.0/
    target: "[[Release/importlib-metadata-8.9.0]]"
  - declared: importlib-metadata any, written when 7.x was the newest
    source: https://pypi.org/project/attrs/23.2.0/
    target: "[[Release/importlib-metadata-9.0.1]]"
  - declared: importlib-metadata any, written when 7.x was the newest
    source: https://pypi.org/project/attrs/23.2.0/
    target: "[[Release/importlib-metadata-9.1.0]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/attrs/23.2.0/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/attrs/23.2.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/attrs/23.2.0/
    target: "[[Release/python-3.15]]"
---

attrs 23, latest patch 23.2.0, released 2023-04-16.
