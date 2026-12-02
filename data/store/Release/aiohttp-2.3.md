---
type: Release
cycle: "2.3"
latest: 2.3.10
lts: false
name: aiohttp-2.3
needs:
  - async-timeout>=1.2.0
  - idna-ssl>=1.0.0
product: aiohttp
registry_source: https://pypi.org/project/aiohttp/2.3.10/
released:
  __type: date
  value: 2017-10-18
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/2.3.10/
    target: "[[Release/multidict-4.5.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/2.3.10/
    target: "[[Release/multidict-4.7.6]]"
  - evidence: wheel
    source: https://pypi.org/project/aiohttp/2.3.10/
    target: "[[Release/python-3.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/2.3.10/
    target: "[[Release/yarl-1.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/2.3.10/
    target: "[[Release/yarl-1.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/2.3.10/
    target: "[[Release/yarl-1.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/2.3.10/
    target: "[[Release/yarl-1.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/2.3.10/
    target: "[[Release/yarl-1.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/2.3.10/
    target: "[[Release/yarl-1.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/2.3.10/
    target: "[[Release/yarl-1.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/2.3.10/
    target: "[[Release/yarl-1.15.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/2.3.10/
    target: "[[Release/yarl-1.15.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/2.3.10/
    target: "[[Release/yarl-1.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/2.3.10/
    target: "[[Release/yarl-1.17]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/2.3.10/
    target: "[[Release/yarl-1.18]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/2.3.10/
    target: "[[Release/yarl-1.19]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/2.3.10/
    target: "[[Release/yarl-1.2.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/2.3.10/
    target: "[[Release/yarl-1.2.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/2.3.10/
    target: "[[Release/yarl-1.20]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/2.3.10/
    target: "[[Release/yarl-1.21]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/2.3.10/
    target: "[[Release/yarl-1.22]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/2.3.10/
    target: "[[Release/yarl-1.23]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/2.3.10/
    target: "[[Release/yarl-1.24]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/2.3.10/
    target: "[[Release/yarl-1.25]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/2.3.10/
    target: "[[Release/yarl-1.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/2.3.10/
    target: "[[Release/yarl-1.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/2.3.10/
    target: "[[Release/yarl-1.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/2.3.10/
    target: "[[Release/yarl-1.6.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/2.3.10/
    target: "[[Release/yarl-1.6.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/2.3.10/
    target: "[[Release/yarl-1.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/2.3.10/
    target: "[[Release/yarl-1.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/2.3.10/
    target: "[[Release/yarl-1.9.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/2.3.10/
    target: "[[Release/yarl-1.9.4]]"
NEXT:
  - "[[Release/aiohttp-3.0]]"
RELEASE_OF:
  - "[[Product/aiohttp]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/2.3.10/
    spec: multidict 4.5.2–4.7.6 (>=4.0.0)
    target: "[[Product/multidict]]"
  - evidence: wheel
    source: https://pypi.org/project/aiohttp/2.3.10/
    spec: Python 3.6
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/2.3.10/
    spec: yarl 1.0–1.25 (>=1.0.0)
    target: "[[Product/yarl]]"
UNDECLARED:
  - declared: multidict >=4.0.0, written when 4.x was the newest
    source: https://pypi.org/project/aiohttp/2.3.10/
    target: "[[Release/multidict-5]]"
  - declared: multidict >=4.0.0, written when 4.x was the newest
    source: https://pypi.org/project/aiohttp/2.3.10/
    target: "[[Release/multidict-6.0.5]]"
  - declared: multidict >=4.0.0, written when 4.x was the newest
    source: https://pypi.org/project/aiohttp/2.3.10/
    target: "[[Release/multidict-6.1.0]]"
  - declared: multidict >=4.0.0, written when 4.x was the newest
    source: https://pypi.org/project/aiohttp/2.3.10/
    target: "[[Release/multidict-6.7.1]]"
  - declared: multidict >=4.0.0, written when 4.x was the newest
    source: https://pypi.org/project/aiohttp/2.3.10/
    target: "[[Release/multidict-6.9.1]]"
  - declared: multidict >=4.0.0, written when 4.x was the newest
    source: https://pypi.org/project/aiohttp/2.3.10/
    target: "[[Release/multidict-7.1.0]]"
  - declared: multidict >=4.0.0, written when 4.x was the newest
    source: https://pypi.org/project/aiohttp/2.3.10/
    target: "[[Release/multidict-7.2.1]]"
---

aiohttp 2.3, latest patch 2.3.10, released 2017-10-18.
