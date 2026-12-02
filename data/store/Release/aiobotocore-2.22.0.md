---
type: Release
cycle: 2.22.0
latest: 2.22.0
lts: false
name: aiobotocore-2.22.0
needs:
  - aioitertools<1.0.0,>=0.5.1
product: aiobotocore
registry_source: https://pypi.org/project/aiobotocore/2.22.0/
released:
  __type: date
  value: 2023-08-11
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/aiobotocore/2.22.0/
    target: "[[Release/aiohttp-3.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiobotocore/2.22.0/
    target: "[[Release/aiohttp-3.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiobotocore/2.22.0/
    target: "[[Release/aiohttp-3.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiobotocore/2.22.0/
    target: "[[Release/aiohttp-3.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiobotocore/2.22.0/
    target: "[[Release/aiohttp-3.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiobotocore/2.22.0/
    target: "[[Release/aiohttp-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiobotocore/2.22.0/
    target: "[[Release/jmespath-0.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiobotocore/2.22.0/
    target: "[[Release/jmespath-0.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiobotocore/2.22.0/
    target: "[[Release/jmespath-1.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiobotocore/2.22.0/
    target: "[[Release/jmespath-1.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiobotocore/2.22.0/
    target: "[[Release/multidict-6.0.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiobotocore/2.22.0/
    target: "[[Release/multidict-6.1.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiobotocore/2.22.0/
    target: "[[Release/multidict-6.7.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiobotocore/2.22.0/
    target: "[[Release/multidict-6.9.1]]"
  - evidence: classifier
    source: https://pypi.org/project/aiobotocore/2.22.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/aiobotocore/2.22.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/aiobotocore/2.22.0/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/aiobotocore/2.22.0/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/aiobotocore/2.22.0/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/aiobotocore/2.22.0/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiobotocore/2.22.0/
    target: "[[Release/python-dateutil-2.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiobotocore/2.22.0/
    target: "[[Release/python-dateutil-2.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiobotocore/2.22.0/
    target: "[[Release/python-dateutil-2.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiobotocore/2.22.0/
    target: "[[Release/python-dateutil-2.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiobotocore/2.22.0/
    target: "[[Release/wrapt-1.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiobotocore/2.22.0/
    target: "[[Release/wrapt-1.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiobotocore/2.22.0/
    target: "[[Release/wrapt-1.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiobotocore/2.22.0/
    target: "[[Release/wrapt-1.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiobotocore/2.22.0/
    target: "[[Release/wrapt-1.14.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiobotocore/2.22.0/
    target: "[[Release/wrapt-1.14.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiobotocore/2.22.0/
    target: "[[Release/wrapt-1.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiobotocore/2.22.0/
    target: "[[Release/wrapt-1.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiobotocore/2.22.0/
    target: "[[Release/wrapt-1.17]]"
NEXT:
  - "[[Release/aiobotocore-2.26.0]]"
RELEASE_OF:
  - "[[Product/aiobotocore]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/aiobotocore/2.22.0/
    spec: aiohttp 3.9–3.14 (<4.0.0,>=3.9.2)
    target: "[[Product/aiohttp]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiobotocore/2.22.0/
    spec: botocore none (<1.37.4,>=1.37.2)
    target: "[[Product/botocore]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiobotocore/2.22.0/
    spec: jmespath 0.9–1.1 (<2.0.0,>=0.7.1)
    target: "[[Product/jmespath]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiobotocore/2.22.0/
    spec: multidict 6.0.5–6.9.1 (<7.0.0,>=6.0.0)
    target: "[[Product/multidict]]"
  - evidence: classifier
    source: https://pypi.org/project/aiobotocore/2.22.0/
    spec: Python 3.8–3.13
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiobotocore/2.22.0/
    spec: python-dateutil 2.6–2.9 (<3.0.0,>=2.1)
    target: "[[Product/python-dateutil]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiobotocore/2.22.0/
    spec: wrapt 1.10–1.17 (<2.0.0,>=1.10.10)
    target: "[[Product/wrapt]]"
UNDECLARED:
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/aiobotocore/2.22.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/aiobotocore/2.22.0/
    target: "[[Release/python-3.15]]"
---

aiobotocore 2.22.0, latest patch 2.22.0, released 2023-08-11.
