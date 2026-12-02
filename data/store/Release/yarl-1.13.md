---
type: Release
cycle: "1.13"
latest: 1.13.1
lts: false
name: yarl-1.13
product: yarl
registry_source: https://pypi.org/project/yarl/1.13.1/
released:
  __type: date
  value: 2024-09-27
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.13.1/
    target: "[[Release/idna-2.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.13.1/
    target: "[[Release/idna-2.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.13.1/
    target: "[[Release/idna-2.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.13.1/
    target: "[[Release/idna-2.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.13.1/
    target: "[[Release/idna-2.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.13.1/
    target: "[[Release/idna-3.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.13.1/
    target: "[[Release/idna-3.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.13.1/
    target: "[[Release/idna-3.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.13.1/
    target: "[[Release/idna-3.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.13.1/
    target: "[[Release/idna-3.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.13.1/
    target: "[[Release/idna-3.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.13.1/
    target: "[[Release/idna-3.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.13.1/
    target: "[[Release/idna-3.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.13.1/
    target: "[[Release/idna-3.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.13.1/
    target: "[[Release/idna-3.17]]"
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.13.1/
    target: "[[Release/idna-3.18]]"
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.13.1/
    target: "[[Release/idna-3.19]]"
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.13.1/
    target: "[[Release/idna-3.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.13.1/
    target: "[[Release/idna-3.20]]"
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.13.1/
    target: "[[Release/idna-3.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.13.1/
    target: "[[Release/idna-3.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.13.1/
    target: "[[Release/idna-3.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.13.1/
    target: "[[Release/idna-3.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.13.1/
    target: "[[Release/idna-3.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.13.1/
    target: "[[Release/idna-3.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.13.1/
    target: "[[Release/idna-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.13.1/
    target: "[[Release/multidict-4.5.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.13.1/
    target: "[[Release/multidict-4.7.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.13.1/
    target: "[[Release/multidict-5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.13.1/
    target: "[[Release/multidict-6.0.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.13.1/
    target: "[[Release/multidict-6.1.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.13.1/
    target: "[[Release/multidict-6.7.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.13.1/
    target: "[[Release/multidict-6.9.1]]"
  - evidence: wheel
    source: https://pypi.org/project/yarl/1.13.1/
    target: "[[Release/python-3.10]]"
  - evidence: wheel
    source: https://pypi.org/project/yarl/1.13.1/
    target: "[[Release/python-3.11]]"
  - evidence: wheel
    source: https://pypi.org/project/yarl/1.13.1/
    target: "[[Release/python-3.12]]"
  - evidence: wheel
    source: https://pypi.org/project/yarl/1.13.1/
    target: "[[Release/python-3.13]]"
  - evidence: wheel
    source: https://pypi.org/project/yarl/1.13.1/
    target: "[[Release/python-3.8]]"
  - evidence: wheel
    source: https://pypi.org/project/yarl/1.13.1/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/yarl-1.14]]"
RELEASE_OF:
  - "[[Product/yarl]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.13.1/
    spec: idna 2.6–3.20 (>=2.0)
    target: "[[Product/idna]]"
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.13.1/
    spec: multidict 4.5.2–6.9.1 (>=4.0)
    target: "[[Product/multidict]]"
  - evidence: wheel
    source: https://pypi.org/project/yarl/1.13.1/
    spec: Python 3.8–3.13
    target: "[[Product/python]]"
UNDECLARED:
  - declared: multidict >=4.0, written when 6.x was the newest
    source: https://pypi.org/project/yarl/1.13.1/
    target: "[[Release/multidict-7.1.0]]"
  - declared: multidict >=4.0, written when 6.x was the newest
    source: https://pypi.org/project/yarl/1.13.1/
    target: "[[Release/multidict-7.2.1]]"
---

yarl 1.13, latest patch 1.13.1, released 2024-09-27.
