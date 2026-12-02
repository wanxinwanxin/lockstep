---
type: Release
cycle: "6"
latest: 6.8.2
lts: false
name: elasticsearch-6
product: elasticsearch
registry_source: https://pypi.org/project/elasticsearch/6.8.2/
released:
  __type: date
  value: 2017-11-14
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/elasticsearch/6.8.2/
    target: "[[Release/python-3.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/elasticsearch/6.8.2/
    target: "[[Release/urllib3-1.22]]"
  - evidence: requires_dist
    source: https://pypi.org/project/elasticsearch/6.8.2/
    target: "[[Release/urllib3-1.23]]"
  - evidence: requires_dist
    source: https://pypi.org/project/elasticsearch/6.8.2/
    target: "[[Release/urllib3-1.24]]"
  - evidence: requires_dist
    source: https://pypi.org/project/elasticsearch/6.8.2/
    target: "[[Release/urllib3-1.25.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/elasticsearch/6.8.2/
    target: "[[Release/urllib3-1.25.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/elasticsearch/6.8.2/
    target: "[[Release/urllib3-1.26.20]]"
  - evidence: requires_dist
    source: https://pypi.org/project/elasticsearch/6.8.2/
    target: "[[Release/urllib3-1.26.9]]"
NEXT:
  - "[[Release/elasticsearch-7.0.5]]"
RELEASE_OF:
  - "[[Product/elasticsearch]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/elasticsearch/6.8.2/
    spec: Python 3.6
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/elasticsearch/6.8.2/
    spec: urllib3 1.22–1.26.20 (>=1.21.1)
    target: "[[Product/urllib3]]"
UNDECLARED:
  - declared: Python 3.2, 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/elasticsearch/6.8.2/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.2, 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/elasticsearch/6.8.2/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.2, 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/elasticsearch/6.8.2/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.2, 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/elasticsearch/6.8.2/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.2, 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/elasticsearch/6.8.2/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.2, 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/elasticsearch/6.8.2/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.2, 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/elasticsearch/6.8.2/
    target: "[[Release/python-3.7]]"
  - declared: Python 3.2, 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/elasticsearch/6.8.2/
    target: "[[Release/python-3.8]]"
  - declared: Python 3.2, 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/elasticsearch/6.8.2/
    target: "[[Release/python-3.9]]"
  - declared: urllib3 >=1.21.1, written when 1.x was the newest
    source: https://pypi.org/project/elasticsearch/6.8.2/
    target: "[[Release/urllib3-2.0]]"
  - declared: urllib3 >=1.21.1, written when 1.x was the newest
    source: https://pypi.org/project/elasticsearch/6.8.2/
    target: "[[Release/urllib3-2.1]]"
  - declared: urllib3 >=1.21.1, written when 1.x was the newest
    source: https://pypi.org/project/elasticsearch/6.8.2/
    target: "[[Release/urllib3-2.2]]"
  - declared: urllib3 >=1.21.1, written when 1.x was the newest
    source: https://pypi.org/project/elasticsearch/6.8.2/
    target: "[[Release/urllib3-2.3]]"
  - declared: urllib3 >=1.21.1, written when 1.x was the newest
    source: https://pypi.org/project/elasticsearch/6.8.2/
    target: "[[Release/urllib3-2.4]]"
  - declared: urllib3 >=1.21.1, written when 1.x was the newest
    source: https://pypi.org/project/elasticsearch/6.8.2/
    target: "[[Release/urllib3-2.5]]"
  - declared: urllib3 >=1.21.1, written when 1.x was the newest
    source: https://pypi.org/project/elasticsearch/6.8.2/
    target: "[[Release/urllib3-2.6]]"
  - declared: urllib3 >=1.21.1, written when 1.x was the newest
    source: https://pypi.org/project/elasticsearch/6.8.2/
    target: "[[Release/urllib3-2.7]]"
  - declared: urllib3 >=1.21.1, written when 1.x was the newest
    source: https://pypi.org/project/elasticsearch/6.8.2/
    target: "[[Release/urllib3-2.8]]"
---

elasticsearch 6, latest patch 6.8.2, released 2017-11-14.
