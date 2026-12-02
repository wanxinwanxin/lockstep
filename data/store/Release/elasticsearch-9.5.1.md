---
type: Release
cycle: 9.5.1
latest: 9.5.1
lts: false
name: elasticsearch-9.5.1
needs:
  - elastic-transport<10,>=9.4.1
product: elasticsearch
registry_source: https://pypi.org/project/elasticsearch/9.5.1/
released:
  __type: date
  value: 2025-10-28
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/elasticsearch/9.5.1/
    target: "[[Release/anyio-1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/elasticsearch/9.5.1/
    target: "[[Release/anyio-2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/elasticsearch/9.5.1/
    target: "[[Release/anyio-3.6.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/elasticsearch/9.5.1/
    target: "[[Release/anyio-3.7.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/elasticsearch/9.5.1/
    target: "[[Release/anyio-4.12.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/elasticsearch/9.5.1/
    target: "[[Release/anyio-4.16.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/elasticsearch/9.5.1/
    target: "[[Release/anyio-4.5.2]]"
  - evidence: classifier
    source: https://pypi.org/project/elasticsearch/9.5.1/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/elasticsearch/9.5.1/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/elasticsearch/9.5.1/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/elasticsearch/9.5.1/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/elasticsearch/9.5.1/
    target: "[[Release/python-3.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/elasticsearch/9.5.1/
    target: "[[Release/python-dateutil-2.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/elasticsearch/9.5.1/
    target: "[[Release/python-dateutil-2.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/elasticsearch/9.5.1/
    target: "[[Release/python-dateutil-2.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/elasticsearch/9.5.1/
    target: "[[Release/python-dateutil-2.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/elasticsearch/9.5.1/
    target: "[[Release/sniffio-0.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/elasticsearch/9.5.1/
    target: "[[Release/sniffio-1.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/elasticsearch/9.5.1/
    target: "[[Release/sniffio-1.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/elasticsearch/9.5.1/
    target: "[[Release/sniffio-1.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/elasticsearch/9.5.1/
    target: "[[Release/sniffio-1.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/elasticsearch/9.5.1/
    target: "[[Release/typing-extensions-3.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/elasticsearch/9.5.1/
    target: "[[Release/typing-extensions-3.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/elasticsearch/9.5.1/
    target: "[[Release/typing-extensions-3.7.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/elasticsearch/9.5.1/
    target: "[[Release/typing-extensions-3.7.4.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/elasticsearch/9.5.1/
    target: "[[Release/typing-extensions-4.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/elasticsearch/9.5.1/
    target: "[[Release/typing-extensions-4.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/elasticsearch/9.5.1/
    target: "[[Release/typing-extensions-4.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/elasticsearch/9.5.1/
    target: "[[Release/typing-extensions-4.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/elasticsearch/9.5.1/
    target: "[[Release/typing-extensions-4.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/elasticsearch/9.5.1/
    target: "[[Release/typing-extensions-4.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/elasticsearch/9.5.1/
    target: "[[Release/typing-extensions-4.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/elasticsearch/9.5.1/
    target: "[[Release/typing-extensions-4.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/elasticsearch/9.5.1/
    target: "[[Release/typing-extensions-4.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/elasticsearch/9.5.1/
    target: "[[Release/typing-extensions-4.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/elasticsearch/9.5.1/
    target: "[[Release/typing-extensions-4.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/elasticsearch/9.5.1/
    target: "[[Release/typing-extensions-4.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/elasticsearch/9.5.1/
    target: "[[Release/typing-extensions-4.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/elasticsearch/9.5.1/
    target: "[[Release/typing-extensions-4.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/elasticsearch/9.5.1/
    target: "[[Release/typing-extensions-4.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/elasticsearch/9.5.1/
    target: "[[Release/typing-extensions-4.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/elasticsearch/9.5.1/
    target: "[[Release/typing-extensions-4.9]]"
RELEASE_OF:
  - "[[Product/elasticsearch]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/elasticsearch/9.5.1/
    spec: anyio 1–4.16.0 (any)
    target: "[[Product/anyio]]"
  - evidence: classifier
    source: https://pypi.org/project/elasticsearch/9.5.1/
    spec: Python 3.10–3.14
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/elasticsearch/9.5.1/
    spec: python-dateutil 2.6–2.9 (any)
    target: "[[Product/python-dateutil]]"
  - evidence: requires_dist
    source: https://pypi.org/project/elasticsearch/9.5.1/
    spec: sniffio 0.0–1.3 (any)
    target: "[[Product/sniffio]]"
  - evidence: requires_dist
    source: https://pypi.org/project/elasticsearch/9.5.1/
    spec: typing-extensions 3.6–4.16 (any)
    target: "[[Product/typing-extensions]]"
UNDECLARED:
  - declared: Python 3.10, 3.11, 3.12, 3.13, 3.14
    source: https://pypi.org/project/elasticsearch/9.5.1/
    target: "[[Release/python-3.15]]"
  - declared: python-dateutil any, written when 2.x was the newest
    source: https://pypi.org/project/elasticsearch/9.5.1/
    target: "[[Release/python-dateutil-3.0]]"
  - declared: python-dateutil any, written when 2.x was the newest
    source: https://pypi.org/project/elasticsearch/9.5.1/
    target: "[[Release/python-dateutil-4.0]]"
---

elasticsearch 9.5.1, latest patch 9.5.1, released 2025-10-28.
