---
type: Release
cycle: 0.11.1
latest: 0.11.1
lts: false
name: aiobotocore-0.11.1
needs:
  - async-generator>=1.10
product: aiobotocore
registry_source: https://pypi.org/project/aiobotocore/0.11.1/
released:
  __type: date
  value: 2018-03-04
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/aiobotocore/0.11.1/
    target: "[[Release/aiohttp-3.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiobotocore/0.11.1/
    target: "[[Release/aiohttp-3.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiobotocore/0.11.1/
    target: "[[Release/aiohttp-3.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiobotocore/0.11.1/
    target: "[[Release/aiohttp-3.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiobotocore/0.11.1/
    target: "[[Release/aiohttp-3.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiobotocore/0.11.1/
    target: "[[Release/aiohttp-3.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiobotocore/0.11.1/
    target: "[[Release/aiohttp-3.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiobotocore/0.11.1/
    target: "[[Release/aiohttp-3.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiobotocore/0.11.1/
    target: "[[Release/aiohttp-3.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiobotocore/0.11.1/
    target: "[[Release/aiohttp-3.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiobotocore/0.11.1/
    target: "[[Release/aiohttp-3.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiobotocore/0.11.1/
    target: "[[Release/aiohttp-3.9]]"
  - evidence: classifier
    source: https://pypi.org/project/aiobotocore/0.11.1/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/aiobotocore/0.11.1/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/aiobotocore/0.11.1/
    target: "[[Release/python-3.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiobotocore/0.11.1/
    target: "[[Release/wrapt-1.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiobotocore/0.11.1/
    target: "[[Release/wrapt-1.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiobotocore/0.11.1/
    target: "[[Release/wrapt-1.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiobotocore/0.11.1/
    target: "[[Release/wrapt-1.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiobotocore/0.11.1/
    target: "[[Release/wrapt-1.14.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiobotocore/0.11.1/
    target: "[[Release/wrapt-1.14.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiobotocore/0.11.1/
    target: "[[Release/wrapt-1.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiobotocore/0.11.1/
    target: "[[Release/wrapt-1.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiobotocore/0.11.1/
    target: "[[Release/wrapt-1.17]]"
NEXT:
  - "[[Release/aiobotocore-0.12.0]]"
RELEASE_OF:
  - "[[Product/aiobotocore]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/aiobotocore/0.11.1/
    spec: aiohttp 3.3–3.14 (>=3.3.1)
    target: "[[Product/aiohttp]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiobotocore/0.11.1/
    spec: botocore none (<1.13.15,>=1.13.14)
    target: "[[Product/botocore]]"
  - evidence: classifier
    source: https://pypi.org/project/aiobotocore/0.11.1/
    spec: Python 3.6–3.8
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiobotocore/0.11.1/
    spec: wrapt 1.10–1.17 (>=1.10.10)
    target: "[[Product/wrapt]]"
UNDECLARED:
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/aiobotocore/0.11.1/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/aiobotocore/0.11.1/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/aiobotocore/0.11.1/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/aiobotocore/0.11.1/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/aiobotocore/0.11.1/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/aiobotocore/0.11.1/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/aiobotocore/0.11.1/
    target: "[[Release/python-3.9]]"
  - declared: wrapt >=1.10.10, written when 1.x was the newest
    source: https://pypi.org/project/aiobotocore/0.11.1/
    target: "[[Release/wrapt-2.0]]"
  - declared: wrapt >=1.10.10, written when 1.x was the newest
    source: https://pypi.org/project/aiobotocore/0.11.1/
    target: "[[Release/wrapt-2.1]]"
  - declared: wrapt >=1.10.10, written when 1.x was the newest
    source: https://pypi.org/project/aiobotocore/0.11.1/
    target: "[[Release/wrapt-2.2]]"
  - declared: wrapt >=1.10.10, written when 1.x was the newest
    source: https://pypi.org/project/aiobotocore/0.11.1/
    target: "[[Release/wrapt-2.3]]"
  - declared: wrapt >=1.10.10, written when 1.x was the newest
    source: https://pypi.org/project/aiobotocore/0.11.1/
    target: "[[Release/wrapt-2.4]]"
  - declared: wrapt >=1.10.10, written when 1.x was the newest
    source: https://pypi.org/project/aiobotocore/0.11.1/
    target: "[[Release/wrapt-2.5]]"
---

aiobotocore 0.11.1, latest patch 0.11.1, released 2018-03-04.
