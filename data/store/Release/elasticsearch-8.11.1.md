---
type: Release
cycle: 8.11.1
latest: 8.11.1
lts: false
name: elasticsearch-8.11.1
needs:
  - elastic-transport<9,>=8
product: elasticsearch
registry_source: https://pypi.org/project/elasticsearch/8.11.1/
released:
  __type: date
  value: 2022-02-10
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/elasticsearch/8.11.1/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/elasticsearch/8.11.1/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/elasticsearch/8.11.1/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/elasticsearch/8.11.1/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/elasticsearch/8.11.1/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/elasticsearch/8.11.1/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/elasticsearch/8.11.1/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/elasticsearch-8.14.0]]"
RELEASE_OF:
  - "[[Product/elasticsearch]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/elasticsearch/8.11.1/
    spec: Python 3.6–3.12
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/elasticsearch/8.11.1/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/elasticsearch/8.11.1/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/elasticsearch/8.11.1/
    target: "[[Release/python-3.15]]"
---

elasticsearch 8.11.1, latest patch 8.11.1, released 2022-02-10.
