---
type: Release
cycle: "1.7"
latest: 1.7.2
lts: false
name: yarl-1.7
product: yarl
registry_source: https://pypi.org/project/yarl/1.7.2/
released:
  __type: date
  value: 2021-10-07
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.7.2/
    target: "[[Release/idna-2.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.7.2/
    target: "[[Release/idna-2.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.7.2/
    target: "[[Release/idna-2.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.7.2/
    target: "[[Release/idna-2.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.7.2/
    target: "[[Release/idna-2.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.7.2/
    target: "[[Release/idna-3.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.7.2/
    target: "[[Release/idna-3.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.7.2/
    target: "[[Release/idna-3.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.7.2/
    target: "[[Release/idna-3.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.7.2/
    target: "[[Release/idna-3.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.7.2/
    target: "[[Release/idna-3.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.7.2/
    target: "[[Release/idna-3.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.7.2/
    target: "[[Release/idna-3.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.7.2/
    target: "[[Release/idna-3.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.7.2/
    target: "[[Release/idna-3.17]]"
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.7.2/
    target: "[[Release/idna-3.18]]"
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.7.2/
    target: "[[Release/idna-3.19]]"
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.7.2/
    target: "[[Release/idna-3.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.7.2/
    target: "[[Release/idna-3.20]]"
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.7.2/
    target: "[[Release/idna-3.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.7.2/
    target: "[[Release/idna-3.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.7.2/
    target: "[[Release/idna-3.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.7.2/
    target: "[[Release/idna-3.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.7.2/
    target: "[[Release/idna-3.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.7.2/
    target: "[[Release/idna-3.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.7.2/
    target: "[[Release/idna-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.7.2/
    target: "[[Release/multidict-4.5.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.7.2/
    target: "[[Release/multidict-4.7.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.7.2/
    target: "[[Release/multidict-5]]"
  - evidence: wheel
    source: https://pypi.org/project/yarl/1.7.2/
    target: "[[Release/python-3.10]]"
  - evidence: wheel
    source: https://pypi.org/project/yarl/1.7.2/
    target: "[[Release/python-3.6]]"
  - evidence: wheel
    source: https://pypi.org/project/yarl/1.7.2/
    target: "[[Release/python-3.7]]"
  - evidence: wheel
    source: https://pypi.org/project/yarl/1.7.2/
    target: "[[Release/python-3.8]]"
  - evidence: wheel
    source: https://pypi.org/project/yarl/1.7.2/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.7.2/
    target: "[[Release/typing-extensions-3.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.7.2/
    target: "[[Release/typing-extensions-3.7.4.3]]"
NEXT:
  - "[[Release/yarl-1.8]]"
RELEASE_OF:
  - "[[Product/yarl]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.7.2/
    spec: idna 2.6–3.20 (>=2.0)
    target: "[[Product/idna]]"
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.7.2/
    spec: multidict 4.5.2–5 (>=4.0)
    target: "[[Product/multidict]]"
  - evidence: wheel
    source: https://pypi.org/project/yarl/1.7.2/
    spec: Python 3.6–3.10
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/yarl/1.7.2/
    spec: typing-extensions 3.7.4.3–3.10 (>=3.7.4)
    target: "[[Product/typing-extensions]]"
UNDECLARED:
  - declared: multidict >=4.0, written when 5.x was the newest
    source: https://pypi.org/project/yarl/1.7.2/
    target: "[[Release/multidict-6.0.5]]"
  - declared: multidict >=4.0, written when 5.x was the newest
    source: https://pypi.org/project/yarl/1.7.2/
    target: "[[Release/multidict-6.1.0]]"
  - declared: multidict >=4.0, written when 5.x was the newest
    source: https://pypi.org/project/yarl/1.7.2/
    target: "[[Release/multidict-6.7.1]]"
  - declared: multidict >=4.0, written when 5.x was the newest
    source: https://pypi.org/project/yarl/1.7.2/
    target: "[[Release/multidict-6.9.1]]"
  - declared: multidict >=4.0, written when 5.x was the newest
    source: https://pypi.org/project/yarl/1.7.2/
    target: "[[Release/multidict-7.1.0]]"
  - declared: multidict >=4.0, written when 5.x was the newest
    source: https://pypi.org/project/yarl/1.7.2/
    target: "[[Release/multidict-7.2.1]]"
  - declared: typing-extensions >=3.7.4, written when 3.x was the newest
    source: https://pypi.org/project/yarl/1.7.2/
    target: "[[Release/typing-extensions-4.0]]"
  - declared: typing-extensions >=3.7.4, written when 3.x was the newest
    source: https://pypi.org/project/yarl/1.7.2/
    target: "[[Release/typing-extensions-4.1]]"
  - declared: typing-extensions >=3.7.4, written when 3.x was the newest
    source: https://pypi.org/project/yarl/1.7.2/
    target: "[[Release/typing-extensions-4.10]]"
  - declared: typing-extensions >=3.7.4, written when 3.x was the newest
    source: https://pypi.org/project/yarl/1.7.2/
    target: "[[Release/typing-extensions-4.11]]"
  - declared: typing-extensions >=3.7.4, written when 3.x was the newest
    source: https://pypi.org/project/yarl/1.7.2/
    target: "[[Release/typing-extensions-4.12]]"
  - declared: typing-extensions >=3.7.4, written when 3.x was the newest
    source: https://pypi.org/project/yarl/1.7.2/
    target: "[[Release/typing-extensions-4.13]]"
  - declared: typing-extensions >=3.7.4, written when 3.x was the newest
    source: https://pypi.org/project/yarl/1.7.2/
    target: "[[Release/typing-extensions-4.14]]"
  - declared: typing-extensions >=3.7.4, written when 3.x was the newest
    source: https://pypi.org/project/yarl/1.7.2/
    target: "[[Release/typing-extensions-4.15]]"
  - declared: typing-extensions >=3.7.4, written when 3.x was the newest
    source: https://pypi.org/project/yarl/1.7.2/
    target: "[[Release/typing-extensions-4.16]]"
  - declared: typing-extensions >=3.7.4, written when 3.x was the newest
    source: https://pypi.org/project/yarl/1.7.2/
    target: "[[Release/typing-extensions-4.2]]"
  - declared: typing-extensions >=3.7.4, written when 3.x was the newest
    source: https://pypi.org/project/yarl/1.7.2/
    target: "[[Release/typing-extensions-4.3]]"
  - declared: typing-extensions >=3.7.4, written when 3.x was the newest
    source: https://pypi.org/project/yarl/1.7.2/
    target: "[[Release/typing-extensions-4.4]]"
  - declared: typing-extensions >=3.7.4, written when 3.x was the newest
    source: https://pypi.org/project/yarl/1.7.2/
    target: "[[Release/typing-extensions-4.5]]"
  - declared: typing-extensions >=3.7.4, written when 3.x was the newest
    source: https://pypi.org/project/yarl/1.7.2/
    target: "[[Release/typing-extensions-4.6]]"
  - declared: typing-extensions >=3.7.4, written when 3.x was the newest
    source: https://pypi.org/project/yarl/1.7.2/
    target: "[[Release/typing-extensions-4.7]]"
  - declared: typing-extensions >=3.7.4, written when 3.x was the newest
    source: https://pypi.org/project/yarl/1.7.2/
    target: "[[Release/typing-extensions-4.8]]"
  - declared: typing-extensions >=3.7.4, written when 3.x was the newest
    source: https://pypi.org/project/yarl/1.7.2/
    target: "[[Release/typing-extensions-4.9]]"
---

yarl 1.7, latest patch 1.7.2, released 2021-10-07.
