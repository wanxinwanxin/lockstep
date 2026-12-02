---
type: Release
cycle: "1.4"
latest: 1.4.2
lts: false
name: yarl-1.4
product: yarl
registry_source: https://pypi.org/project/yarl/1.4.2/
released:
  __type: date
  value: 2019-11-29
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.4.2/
    target: "[[Release/idna-2.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.4.2/
    target: "[[Release/idna-2.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.4.2/
    target: "[[Release/idna-2.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.4.2/
    target: "[[Release/idna-2.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.4.2/
    target: "[[Release/idna-2.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.4.2/
    target: "[[Release/multidict-4.5.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.4.2/
    target: "[[Release/multidict-4.7.6]]"
  - evidence: wheel
    source: https://pypi.org/project/yarl/1.4.2/
    target: "[[Release/python-3.6]]"
  - evidence: wheel
    source: https://pypi.org/project/yarl/1.4.2/
    target: "[[Release/python-3.7]]"
  - evidence: wheel
    source: https://pypi.org/project/yarl/1.4.2/
    target: "[[Release/python-3.8]]"
NEXT:
  - "[[Release/yarl-1.5]]"
RELEASE_OF:
  - "[[Product/yarl]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.4.2/
    spec: idna 2.6–2.10 (>=2.0)
    target: "[[Product/idna]]"
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.4.2/
    spec: multidict 4.5.2–4.7.6 (>=4.0)
    target: "[[Product/multidict]]"
  - evidence: wheel
    source: https://pypi.org/project/yarl/1.4.2/
    spec: Python 3.6–3.8
    target: "[[Product/python]]"
UNDECLARED:
  - declared: idna >=2.0, written when 2.x was the newest
    source: https://pypi.org/project/yarl/1.4.2/
    target: "[[Release/idna-3.0]]"
  - declared: idna >=2.0, written when 2.x was the newest
    source: https://pypi.org/project/yarl/1.4.2/
    target: "[[Release/idna-3.1]]"
  - declared: idna >=2.0, written when 2.x was the newest
    source: https://pypi.org/project/yarl/1.4.2/
    target: "[[Release/idna-3.10]]"
  - declared: idna >=2.0, written when 2.x was the newest
    source: https://pypi.org/project/yarl/1.4.2/
    target: "[[Release/idna-3.11]]"
  - declared: idna >=2.0, written when 2.x was the newest
    source: https://pypi.org/project/yarl/1.4.2/
    target: "[[Release/idna-3.12]]"
  - declared: idna >=2.0, written when 2.x was the newest
    source: https://pypi.org/project/yarl/1.4.2/
    target: "[[Release/idna-3.13]]"
  - declared: idna >=2.0, written when 2.x was the newest
    source: https://pypi.org/project/yarl/1.4.2/
    target: "[[Release/idna-3.14]]"
  - declared: idna >=2.0, written when 2.x was the newest
    source: https://pypi.org/project/yarl/1.4.2/
    target: "[[Release/idna-3.15]]"
  - declared: idna >=2.0, written when 2.x was the newest
    source: https://pypi.org/project/yarl/1.4.2/
    target: "[[Release/idna-3.16]]"
  - declared: idna >=2.0, written when 2.x was the newest
    source: https://pypi.org/project/yarl/1.4.2/
    target: "[[Release/idna-3.17]]"
  - declared: idna >=2.0, written when 2.x was the newest
    source: https://pypi.org/project/yarl/1.4.2/
    target: "[[Release/idna-3.18]]"
  - declared: idna >=2.0, written when 2.x was the newest
    source: https://pypi.org/project/yarl/1.4.2/
    target: "[[Release/idna-3.19]]"
  - declared: idna >=2.0, written when 2.x was the newest
    source: https://pypi.org/project/yarl/1.4.2/
    target: "[[Release/idna-3.2]]"
  - declared: idna >=2.0, written when 2.x was the newest
    source: https://pypi.org/project/yarl/1.4.2/
    target: "[[Release/idna-3.20]]"
  - declared: idna >=2.0, written when 2.x was the newest
    source: https://pypi.org/project/yarl/1.4.2/
    target: "[[Release/idna-3.3]]"
  - declared: idna >=2.0, written when 2.x was the newest
    source: https://pypi.org/project/yarl/1.4.2/
    target: "[[Release/idna-3.4]]"
  - declared: idna >=2.0, written when 2.x was the newest
    source: https://pypi.org/project/yarl/1.4.2/
    target: "[[Release/idna-3.5]]"
  - declared: idna >=2.0, written when 2.x was the newest
    source: https://pypi.org/project/yarl/1.4.2/
    target: "[[Release/idna-3.6]]"
  - declared: idna >=2.0, written when 2.x was the newest
    source: https://pypi.org/project/yarl/1.4.2/
    target: "[[Release/idna-3.7]]"
  - declared: idna >=2.0, written when 2.x was the newest
    source: https://pypi.org/project/yarl/1.4.2/
    target: "[[Release/idna-3.8]]"
  - declared: idna >=2.0, written when 2.x was the newest
    source: https://pypi.org/project/yarl/1.4.2/
    target: "[[Release/idna-3.9]]"
  - declared: multidict >=4.0, written when 4.x was the newest
    source: https://pypi.org/project/yarl/1.4.2/
    target: "[[Release/multidict-5]]"
  - declared: multidict >=4.0, written when 4.x was the newest
    source: https://pypi.org/project/yarl/1.4.2/
    target: "[[Release/multidict-6.0.5]]"
  - declared: multidict >=4.0, written when 4.x was the newest
    source: https://pypi.org/project/yarl/1.4.2/
    target: "[[Release/multidict-6.1.0]]"
  - declared: multidict >=4.0, written when 4.x was the newest
    source: https://pypi.org/project/yarl/1.4.2/
    target: "[[Release/multidict-6.7.1]]"
  - declared: multidict >=4.0, written when 4.x was the newest
    source: https://pypi.org/project/yarl/1.4.2/
    target: "[[Release/multidict-6.9.1]]"
  - declared: multidict >=4.0, written when 4.x was the newest
    source: https://pypi.org/project/yarl/1.4.2/
    target: "[[Release/multidict-7.1.0]]"
  - declared: multidict >=4.0, written when 4.x was the newest
    source: https://pypi.org/project/yarl/1.4.2/
    target: "[[Release/multidict-7.2.1]]"
---

yarl 1.4, latest patch 1.4.2, released 2019-11-29.
