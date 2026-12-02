---
type: Release
cycle: "1"
latest: 1.4.0
lts: false
name: anyio-1
product: anyio
registry_source: https://pypi.org/project/anyio/1.4.0/
released:
  __type: date
  value: 2019-05-14
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/anyio/1.4.0/
    target: "[[Release/idna-2.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/anyio/1.4.0/
    target: "[[Release/idna-2.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/anyio/1.4.0/
    target: "[[Release/idna-2.9]]"
  - evidence: classifier
    source: https://pypi.org/project/anyio/1.4.0/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/anyio/1.4.0/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/anyio/1.4.0/
    target: "[[Release/python-3.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/anyio/1.4.0/
    target: "[[Release/sniffio-1.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/anyio/1.4.0/
    target: "[[Release/sniffio-1.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/anyio/1.4.0/
    target: "[[Release/sniffio-1.3]]"
NEXT:
  - "[[Release/anyio-2]]"
RELEASE_OF:
  - "[[Product/anyio]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/anyio/1.4.0/
    spec: idna 2.8–2.10 (>=2.8)
    target: "[[Product/idna]]"
  - evidence: classifier
    source: https://pypi.org/project/anyio/1.4.0/
    spec: Python 3.6–3.8
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/anyio/1.4.0/
    spec: sniffio 1.1–1.3 (>=1.1)
    target: "[[Product/sniffio]]"
UNDECLARED:
  - declared: idna >=2.8, written when 2.x was the newest
    source: https://pypi.org/project/anyio/1.4.0/
    target: "[[Release/idna-3.0]]"
  - declared: idna >=2.8, written when 2.x was the newest
    source: https://pypi.org/project/anyio/1.4.0/
    target: "[[Release/idna-3.1]]"
  - declared: idna >=2.8, written when 2.x was the newest
    source: https://pypi.org/project/anyio/1.4.0/
    target: "[[Release/idna-3.10]]"
  - declared: idna >=2.8, written when 2.x was the newest
    source: https://pypi.org/project/anyio/1.4.0/
    target: "[[Release/idna-3.11]]"
  - declared: idna >=2.8, written when 2.x was the newest
    source: https://pypi.org/project/anyio/1.4.0/
    target: "[[Release/idna-3.12]]"
  - declared: idna >=2.8, written when 2.x was the newest
    source: https://pypi.org/project/anyio/1.4.0/
    target: "[[Release/idna-3.13]]"
  - declared: idna >=2.8, written when 2.x was the newest
    source: https://pypi.org/project/anyio/1.4.0/
    target: "[[Release/idna-3.14]]"
  - declared: idna >=2.8, written when 2.x was the newest
    source: https://pypi.org/project/anyio/1.4.0/
    target: "[[Release/idna-3.15]]"
  - declared: idna >=2.8, written when 2.x was the newest
    source: https://pypi.org/project/anyio/1.4.0/
    target: "[[Release/idna-3.16]]"
  - declared: idna >=2.8, written when 2.x was the newest
    source: https://pypi.org/project/anyio/1.4.0/
    target: "[[Release/idna-3.17]]"
  - declared: idna >=2.8, written when 2.x was the newest
    source: https://pypi.org/project/anyio/1.4.0/
    target: "[[Release/idna-3.18]]"
  - declared: idna >=2.8, written when 2.x was the newest
    source: https://pypi.org/project/anyio/1.4.0/
    target: "[[Release/idna-3.19]]"
  - declared: idna >=2.8, written when 2.x was the newest
    source: https://pypi.org/project/anyio/1.4.0/
    target: "[[Release/idna-3.2]]"
  - declared: idna >=2.8, written when 2.x was the newest
    source: https://pypi.org/project/anyio/1.4.0/
    target: "[[Release/idna-3.20]]"
  - declared: idna >=2.8, written when 2.x was the newest
    source: https://pypi.org/project/anyio/1.4.0/
    target: "[[Release/idna-3.3]]"
  - declared: idna >=2.8, written when 2.x was the newest
    source: https://pypi.org/project/anyio/1.4.0/
    target: "[[Release/idna-3.4]]"
  - declared: idna >=2.8, written when 2.x was the newest
    source: https://pypi.org/project/anyio/1.4.0/
    target: "[[Release/idna-3.5]]"
  - declared: idna >=2.8, written when 2.x was the newest
    source: https://pypi.org/project/anyio/1.4.0/
    target: "[[Release/idna-3.6]]"
  - declared: idna >=2.8, written when 2.x was the newest
    source: https://pypi.org/project/anyio/1.4.0/
    target: "[[Release/idna-3.7]]"
  - declared: idna >=2.8, written when 2.x was the newest
    source: https://pypi.org/project/anyio/1.4.0/
    target: "[[Release/idna-3.8]]"
  - declared: idna >=2.8, written when 2.x was the newest
    source: https://pypi.org/project/anyio/1.4.0/
    target: "[[Release/idna-3.9]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/anyio/1.4.0/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/anyio/1.4.0/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/anyio/1.4.0/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/anyio/1.4.0/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/anyio/1.4.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/anyio/1.4.0/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/anyio/1.4.0/
    target: "[[Release/python-3.9]]"
---

anyio 1, latest patch 1.4.0, released 2019-05-14.
