---
type: Release
cycle: 1.6.3
latest: 1.6.3
lts: false
name: yarl-1.6.3
product: yarl
registry_source: https://pypi.org/project/yarl/1.6.3/
released:
  __type: date
  value: 2020-10-12
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.6.3/
    target: "[[Release/idna-2.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.6.3/
    target: "[[Release/idna-2.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.6.3/
    target: "[[Release/idna-2.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.6.3/
    target: "[[Release/idna-2.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.6.3/
    target: "[[Release/idna-2.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.6.3/
    target: "[[Release/multidict-4.5.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.6.3/
    target: "[[Release/multidict-4.7.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.6.3/
    target: "[[Release/multidict-5]]"
  - evidence: wheel
    source: https://pypi.org/project/yarl/1.6.3/
    target: "[[Release/python-3.6]]"
  - evidence: wheel
    source: https://pypi.org/project/yarl/1.6.3/
    target: "[[Release/python-3.7]]"
  - evidence: wheel
    source: https://pypi.org/project/yarl/1.6.3/
    target: "[[Release/python-3.8]]"
  - evidence: wheel
    source: https://pypi.org/project/yarl/1.6.3/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.6.3/
    target: "[[Release/typing-extensions-3.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.6.3/
    target: "[[Release/typing-extensions-3.7.4.3]]"
NEXT:
  - "[[Release/yarl-1.7]]"
RELEASE_OF:
  - "[[Product/yarl]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.6.3/
    spec: idna 2.6–2.10 (>=2.0)
    target: "[[Product/idna]]"
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.6.3/
    spec: multidict 4.5.2–5 (>=4.0)
    target: "[[Product/multidict]]"
  - evidence: wheel
    source: https://pypi.org/project/yarl/1.6.3/
    spec: Python 3.6–3.9
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.6.3/
    spec: typing-extensions 3.7.4.3–3.10 (>=3.7.4)
    target: "[[Product/typing-extensions]]"
UNDECLARED:
  - declared: idna >=2.0, written when 2.x was the newest
    source: https://pypi.org/project/yarl/1.6.3/
    target: "[[Release/idna-3.0]]"
  - declared: idna >=2.0, written when 2.x was the newest
    source: https://pypi.org/project/yarl/1.6.3/
    target: "[[Release/idna-3.1]]"
  - declared: idna >=2.0, written when 2.x was the newest
    source: https://pypi.org/project/yarl/1.6.3/
    target: "[[Release/idna-3.10]]"
  - declared: idna >=2.0, written when 2.x was the newest
    source: https://pypi.org/project/yarl/1.6.3/
    target: "[[Release/idna-3.11]]"
  - declared: idna >=2.0, written when 2.x was the newest
    source: https://pypi.org/project/yarl/1.6.3/
    target: "[[Release/idna-3.12]]"
  - declared: idna >=2.0, written when 2.x was the newest
    source: https://pypi.org/project/yarl/1.6.3/
    target: "[[Release/idna-3.13]]"
  - declared: idna >=2.0, written when 2.x was the newest
    source: https://pypi.org/project/yarl/1.6.3/
    target: "[[Release/idna-3.14]]"
  - declared: idna >=2.0, written when 2.x was the newest
    source: https://pypi.org/project/yarl/1.6.3/
    target: "[[Release/idna-3.15]]"
  - declared: idna >=2.0, written when 2.x was the newest
    source: https://pypi.org/project/yarl/1.6.3/
    target: "[[Release/idna-3.16]]"
  - declared: idna >=2.0, written when 2.x was the newest
    source: https://pypi.org/project/yarl/1.6.3/
    target: "[[Release/idna-3.17]]"
  - declared: idna >=2.0, written when 2.x was the newest
    source: https://pypi.org/project/yarl/1.6.3/
    target: "[[Release/idna-3.18]]"
  - declared: idna >=2.0, written when 2.x was the newest
    source: https://pypi.org/project/yarl/1.6.3/
    target: "[[Release/idna-3.19]]"
  - declared: idna >=2.0, written when 2.x was the newest
    source: https://pypi.org/project/yarl/1.6.3/
    target: "[[Release/idna-3.2]]"
  - declared: idna >=2.0, written when 2.x was the newest
    source: https://pypi.org/project/yarl/1.6.3/
    target: "[[Release/idna-3.20]]"
  - declared: idna >=2.0, written when 2.x was the newest
    source: https://pypi.org/project/yarl/1.6.3/
    target: "[[Release/idna-3.3]]"
  - declared: idna >=2.0, written when 2.x was the newest
    source: https://pypi.org/project/yarl/1.6.3/
    target: "[[Release/idna-3.4]]"
  - declared: idna >=2.0, written when 2.x was the newest
    source: https://pypi.org/project/yarl/1.6.3/
    target: "[[Release/idna-3.5]]"
  - declared: idna >=2.0, written when 2.x was the newest
    source: https://pypi.org/project/yarl/1.6.3/
    target: "[[Release/idna-3.6]]"
  - declared: idna >=2.0, written when 2.x was the newest
    source: https://pypi.org/project/yarl/1.6.3/
    target: "[[Release/idna-3.7]]"
  - declared: idna >=2.0, written when 2.x was the newest
    source: https://pypi.org/project/yarl/1.6.3/
    target: "[[Release/idna-3.8]]"
  - declared: idna >=2.0, written when 2.x was the newest
    source: https://pypi.org/project/yarl/1.6.3/
    target: "[[Release/idna-3.9]]"
  - declared: multidict >=4.0, written when 5.x was the newest
    source: https://pypi.org/project/yarl/1.6.3/
    target: "[[Release/multidict-6.0.5]]"
  - declared: multidict >=4.0, written when 5.x was the newest
    source: https://pypi.org/project/yarl/1.6.3/
    target: "[[Release/multidict-6.1.0]]"
  - declared: multidict >=4.0, written when 5.x was the newest
    source: https://pypi.org/project/yarl/1.6.3/
    target: "[[Release/multidict-6.7.1]]"
  - declared: multidict >=4.0, written when 5.x was the newest
    source: https://pypi.org/project/yarl/1.6.3/
    target: "[[Release/multidict-6.9.1]]"
  - declared: multidict >=4.0, written when 5.x was the newest
    source: https://pypi.org/project/yarl/1.6.3/
    target: "[[Release/multidict-7.1.0]]"
  - declared: multidict >=4.0, written when 5.x was the newest
    source: https://pypi.org/project/yarl/1.6.3/
    target: "[[Release/multidict-7.2.1]]"
  - declared: typing-extensions >=3.7.4, written when 3.x was the newest
    source: https://pypi.org/project/yarl/1.6.3/
    target: "[[Release/typing-extensions-4.0]]"
  - declared: typing-extensions >=3.7.4, written when 3.x was the newest
    source: https://pypi.org/project/yarl/1.6.3/
    target: "[[Release/typing-extensions-4.1]]"
  - declared: typing-extensions >=3.7.4, written when 3.x was the newest
    source: https://pypi.org/project/yarl/1.6.3/
    target: "[[Release/typing-extensions-4.10]]"
  - declared: typing-extensions >=3.7.4, written when 3.x was the newest
    source: https://pypi.org/project/yarl/1.6.3/
    target: "[[Release/typing-extensions-4.11]]"
  - declared: typing-extensions >=3.7.4, written when 3.x was the newest
    source: https://pypi.org/project/yarl/1.6.3/
    target: "[[Release/typing-extensions-4.12]]"
  - declared: typing-extensions >=3.7.4, written when 3.x was the newest
    source: https://pypi.org/project/yarl/1.6.3/
    target: "[[Release/typing-extensions-4.13]]"
  - declared: typing-extensions >=3.7.4, written when 3.x was the newest
    source: https://pypi.org/project/yarl/1.6.3/
    target: "[[Release/typing-extensions-4.14]]"
  - declared: typing-extensions >=3.7.4, written when 3.x was the newest
    source: https://pypi.org/project/yarl/1.6.3/
    target: "[[Release/typing-extensions-4.15]]"
  - declared: typing-extensions >=3.7.4, written when 3.x was the newest
    source: https://pypi.org/project/yarl/1.6.3/
    target: "[[Release/typing-extensions-4.16]]"
  - declared: typing-extensions >=3.7.4, written when 3.x was the newest
    source: https://pypi.org/project/yarl/1.6.3/
    target: "[[Release/typing-extensions-4.2]]"
  - declared: typing-extensions >=3.7.4, written when 3.x was the newest
    source: https://pypi.org/project/yarl/1.6.3/
    target: "[[Release/typing-extensions-4.3]]"
  - declared: typing-extensions >=3.7.4, written when 3.x was the newest
    source: https://pypi.org/project/yarl/1.6.3/
    target: "[[Release/typing-extensions-4.4]]"
  - declared: typing-extensions >=3.7.4, written when 3.x was the newest
    source: https://pypi.org/project/yarl/1.6.3/
    target: "[[Release/typing-extensions-4.5]]"
  - declared: typing-extensions >=3.7.4, written when 3.x was the newest
    source: https://pypi.org/project/yarl/1.6.3/
    target: "[[Release/typing-extensions-4.6]]"
  - declared: typing-extensions >=3.7.4, written when 3.x was the newest
    source: https://pypi.org/project/yarl/1.6.3/
    target: "[[Release/typing-extensions-4.7]]"
  - declared: typing-extensions >=3.7.4, written when 3.x was the newest
    source: https://pypi.org/project/yarl/1.6.3/
    target: "[[Release/typing-extensions-4.8]]"
  - declared: typing-extensions >=3.7.4, written when 3.x was the newest
    source: https://pypi.org/project/yarl/1.6.3/
    target: "[[Release/typing-extensions-4.9]]"
---

yarl 1.6.3, latest patch 1.6.3, released 2020-10-12.
