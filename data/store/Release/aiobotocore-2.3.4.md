---
type: Release
cycle: 2.3.4
latest: 2.3.4
lts: false
name: aiobotocore-2.3.4
needs:
  - aioitertools>=0.5.1
  - async-generator; python_version < "3.7"
product: aiobotocore
registry_source: https://pypi.org/project/aiobotocore/2.3.4/
released:
  __type: date
  value: 2021-11-02
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/aiobotocore/2.3.4/
    target: "[[Release/aiohttp-3.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiobotocore/2.3.4/
    target: "[[Release/aiohttp-3.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiobotocore/2.3.4/
    target: "[[Release/aiohttp-3.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiobotocore/2.3.4/
    target: "[[Release/aiohttp-3.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiobotocore/2.3.4/
    target: "[[Release/aiohttp-3.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiobotocore/2.3.4/
    target: "[[Release/aiohttp-3.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiobotocore/2.3.4/
    target: "[[Release/aiohttp-3.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiobotocore/2.3.4/
    target: "[[Release/aiohttp-3.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiobotocore/2.3.4/
    target: "[[Release/aiohttp-3.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiobotocore/2.3.4/
    target: "[[Release/aiohttp-3.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiobotocore/2.3.4/
    target: "[[Release/aiohttp-3.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiobotocore/2.3.4/
    target: "[[Release/aiohttp-3.9]]"
  - evidence: classifier
    source: https://pypi.org/project/aiobotocore/2.3.4/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/aiobotocore/2.3.4/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/aiobotocore/2.3.4/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/aiobotocore/2.3.4/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/aiobotocore/2.3.4/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiobotocore/2.3.4/
    target: "[[Release/wrapt-1.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiobotocore/2.3.4/
    target: "[[Release/wrapt-1.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiobotocore/2.3.4/
    target: "[[Release/wrapt-1.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiobotocore/2.3.4/
    target: "[[Release/wrapt-1.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiobotocore/2.3.4/
    target: "[[Release/wrapt-1.14.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiobotocore/2.3.4/
    target: "[[Release/wrapt-1.14.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiobotocore/2.3.4/
    target: "[[Release/wrapt-1.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiobotocore/2.3.4/
    target: "[[Release/wrapt-1.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiobotocore/2.3.4/
    target: "[[Release/wrapt-1.17]]"
NEXT:
  - "[[Release/aiobotocore-2.5.4]]"
RELEASE_OF:
  - "[[Product/aiobotocore]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/aiobotocore/2.3.4/
    spec: aiohttp 3.3–3.14 (>=3.3.1)
    target: "[[Product/aiohttp]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiobotocore/2.3.4/
    spec: botocore none (<1.24.22,>=1.24.21)
    target: "[[Product/botocore]]"
  - evidence: classifier
    source: https://pypi.org/project/aiobotocore/2.3.4/
    spec: Python 3.6–3.10
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiobotocore/2.3.4/
    spec: wrapt 1.10–1.17 (>=1.10.10)
    target: "[[Product/wrapt]]"
UNDECLARED:
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/aiobotocore/2.3.4/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/aiobotocore/2.3.4/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/aiobotocore/2.3.4/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/aiobotocore/2.3.4/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/aiobotocore/2.3.4/
    target: "[[Release/python-3.15]]"
  - declared: wrapt >=1.10.10, written when 1.x was the newest
    source: https://pypi.org/project/aiobotocore/2.3.4/
    target: "[[Release/wrapt-2.0]]"
  - declared: wrapt >=1.10.10, written when 1.x was the newest
    source: https://pypi.org/project/aiobotocore/2.3.4/
    target: "[[Release/wrapt-2.1]]"
  - declared: wrapt >=1.10.10, written when 1.x was the newest
    source: https://pypi.org/project/aiobotocore/2.3.4/
    target: "[[Release/wrapt-2.2]]"
  - declared: wrapt >=1.10.10, written when 1.x was the newest
    source: https://pypi.org/project/aiobotocore/2.3.4/
    target: "[[Release/wrapt-2.3]]"
  - declared: wrapt >=1.10.10, written when 1.x was the newest
    source: https://pypi.org/project/aiobotocore/2.3.4/
    target: "[[Release/wrapt-2.4]]"
  - declared: wrapt >=1.10.10, written when 1.x was the newest
    source: https://pypi.org/project/aiobotocore/2.3.4/
    target: "[[Release/wrapt-2.5]]"
---

aiobotocore 2.3.4, latest patch 2.3.4, released 2021-11-02.
