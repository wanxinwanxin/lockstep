---
type: Release
cycle: 8.19.3
latest: 8.19.3
lts: false
name: elasticsearch-8.19.3
needs:
  - elastic-transport<9,>=8.15.1
product: elasticsearch
registry_source: https://pypi.org/project/elasticsearch/8.19.3/
released:
  __type: date
  value: 2024-08-13
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/elasticsearch/8.19.3/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/elasticsearch/8.19.3/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/elasticsearch/8.19.3/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/elasticsearch/8.19.3/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/elasticsearch/8.19.3/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/elasticsearch/8.19.3/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/elasticsearch/8.19.3/
    target: "[[Release/python-dateutil-2.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/elasticsearch/8.19.3/
    target: "[[Release/python-dateutil-2.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/elasticsearch/8.19.3/
    target: "[[Release/python-dateutil-2.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/elasticsearch/8.19.3/
    target: "[[Release/python-dateutil-2.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/elasticsearch/8.19.3/
    target: "[[Release/typing-extensions-3.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/elasticsearch/8.19.3/
    target: "[[Release/typing-extensions-3.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/elasticsearch/8.19.3/
    target: "[[Release/typing-extensions-3.7.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/elasticsearch/8.19.3/
    target: "[[Release/typing-extensions-3.7.4.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/elasticsearch/8.19.3/
    target: "[[Release/typing-extensions-4.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/elasticsearch/8.19.3/
    target: "[[Release/typing-extensions-4.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/elasticsearch/8.19.3/
    target: "[[Release/typing-extensions-4.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/elasticsearch/8.19.3/
    target: "[[Release/typing-extensions-4.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/elasticsearch/8.19.3/
    target: "[[Release/typing-extensions-4.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/elasticsearch/8.19.3/
    target: "[[Release/typing-extensions-4.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/elasticsearch/8.19.3/
    target: "[[Release/typing-extensions-4.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/elasticsearch/8.19.3/
    target: "[[Release/typing-extensions-4.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/elasticsearch/8.19.3/
    target: "[[Release/typing-extensions-4.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/elasticsearch/8.19.3/
    target: "[[Release/typing-extensions-4.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/elasticsearch/8.19.3/
    target: "[[Release/typing-extensions-4.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/elasticsearch/8.19.3/
    target: "[[Release/typing-extensions-4.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/elasticsearch/8.19.3/
    target: "[[Release/typing-extensions-4.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/elasticsearch/8.19.3/
    target: "[[Release/typing-extensions-4.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/elasticsearch/8.19.3/
    target: "[[Release/typing-extensions-4.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/elasticsearch/8.19.3/
    target: "[[Release/typing-extensions-4.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/elasticsearch/8.19.3/
    target: "[[Release/typing-extensions-4.9]]"
NEXT:
  - "[[Release/elasticsearch-9.0.5]]"
RELEASE_OF:
  - "[[Product/elasticsearch]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/elasticsearch/8.19.3/
    spec: Python 3.8–3.13
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/elasticsearch/8.19.3/
    spec: python-dateutil 2.6–2.9 (any)
    target: "[[Product/python-dateutil]]"
  - evidence: requires_dist
    source: https://pypi.org/project/elasticsearch/8.19.3/
    spec: typing-extensions 3.6–4.16 (any)
    target: "[[Product/typing-extensions]]"
UNDECLARED:
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/elasticsearch/8.19.3/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/elasticsearch/8.19.3/
    target: "[[Release/python-3.15]]"
  - declared: python-dateutil any, written when 2.x was the newest
    source: https://pypi.org/project/elasticsearch/8.19.3/
    target: "[[Release/python-dateutil-3.0]]"
  - declared: python-dateutil any, written when 2.x was the newest
    source: https://pypi.org/project/elasticsearch/8.19.3/
    target: "[[Release/python-dateutil-4.0]]"
---

elasticsearch 8.19.3, latest patch 8.19.3, released 2024-08-13.
