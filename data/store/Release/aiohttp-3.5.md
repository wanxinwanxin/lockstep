---
type: Release
cycle: "3.5"
latest: 3.5.4
lts: false
name: aiohttp-3.5
needs:
  - async-timeout<4.0,>=3.0
  - chardet<4.0,>=2.0
  - idna-ssl>=1.0; python_version < "3.7"
product: aiohttp
registry_source: https://pypi.org/project/aiohttp/3.5.4/
released:
  __type: date
  value: 2018-12-22
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.5.4/
    target: "[[Release/attrs-17]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.5.4/
    target: "[[Release/attrs-18]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.5.4/
    target: "[[Release/multidict-4.5.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.5.4/
    target: "[[Release/multidict-4.7.6]]"
  - evidence: wheel
    source: https://pypi.org/project/aiohttp/3.5.4/
    target: "[[Release/python-3.6]]"
  - evidence: wheel
    source: https://pypi.org/project/aiohttp/3.5.4/
    target: "[[Release/python-3.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.5.4/
    target: "[[Release/typing-extensions-3.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.5.4/
    target: "[[Release/typing-extensions-3.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.5.4/
    target: "[[Release/typing-extensions-3.7.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.5.4/
    target: "[[Release/typing-extensions-3.7.4.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.5.4/
    target: "[[Release/yarl-1.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.5.4/
    target: "[[Release/yarl-1.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.5.4/
    target: "[[Release/yarl-1.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.5.4/
    target: "[[Release/yarl-1.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.5.4/
    target: "[[Release/yarl-1.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.5.4/
    target: "[[Release/yarl-1.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.5.4/
    target: "[[Release/yarl-1.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.5.4/
    target: "[[Release/yarl-1.15.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.5.4/
    target: "[[Release/yarl-1.15.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.5.4/
    target: "[[Release/yarl-1.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.5.4/
    target: "[[Release/yarl-1.17]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.5.4/
    target: "[[Release/yarl-1.18]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.5.4/
    target: "[[Release/yarl-1.19]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.5.4/
    target: "[[Release/yarl-1.2.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.5.4/
    target: "[[Release/yarl-1.2.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.5.4/
    target: "[[Release/yarl-1.20]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.5.4/
    target: "[[Release/yarl-1.21]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.5.4/
    target: "[[Release/yarl-1.22]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.5.4/
    target: "[[Release/yarl-1.23]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.5.4/
    target: "[[Release/yarl-1.24]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.5.4/
    target: "[[Release/yarl-1.25]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.5.4/
    target: "[[Release/yarl-1.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.5.4/
    target: "[[Release/yarl-1.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.5.4/
    target: "[[Release/yarl-1.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.5.4/
    target: "[[Release/yarl-1.6.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.5.4/
    target: "[[Release/yarl-1.6.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.5.4/
    target: "[[Release/yarl-1.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.5.4/
    target: "[[Release/yarl-1.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.5.4/
    target: "[[Release/yarl-1.9.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.5.4/
    target: "[[Release/yarl-1.9.4]]"
NEXT:
  - "[[Release/aiohttp-3.6]]"
RELEASE_OF:
  - "[[Product/aiohttp]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.5.4/
    spec: attrs 17–18 (>=17.3.0)
    target: "[[Product/attrs]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.5.4/
    spec: multidict 4.5.2–4.7.6 (<5.0,>=4.0)
    target: "[[Product/multidict]]"
  - evidence: wheel
    source: https://pypi.org/project/aiohttp/3.5.4/
    spec: Python 3.6–3.7
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.5.4/
    spec: typing-extensions 3.6–3.10 (>=3.6.5)
    target: "[[Product/typing-extensions]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.5.4/
    spec: yarl 1.0–1.25 (<2.0,>=1.0)
    target: "[[Product/yarl]]"
UNDECLARED:
  - declared: attrs >=17.3.0, written when 18.x was the newest
    source: https://pypi.org/project/aiohttp/3.5.4/
    target: "[[Release/attrs-19]]"
  - declared: attrs >=17.3.0, written when 18.x was the newest
    source: https://pypi.org/project/aiohttp/3.5.4/
    target: "[[Release/attrs-20]]"
  - declared: attrs >=17.3.0, written when 18.x was the newest
    source: https://pypi.org/project/aiohttp/3.5.4/
    target: "[[Release/attrs-21]]"
  - declared: attrs >=17.3.0, written when 18.x was the newest
    source: https://pypi.org/project/aiohttp/3.5.4/
    target: "[[Release/attrs-22.1.0]]"
  - declared: attrs >=17.3.0, written when 18.x was the newest
    source: https://pypi.org/project/aiohttp/3.5.4/
    target: "[[Release/attrs-22.2.0]]"
  - declared: attrs >=17.3.0, written when 18.x was the newest
    source: https://pypi.org/project/aiohttp/3.5.4/
    target: "[[Release/attrs-23]]"
  - declared: attrs >=17.3.0, written when 18.x was the newest
    source: https://pypi.org/project/aiohttp/3.5.4/
    target: "[[Release/attrs-24.2.0]]"
  - declared: attrs >=17.3.0, written when 18.x was the newest
    source: https://pypi.org/project/aiohttp/3.5.4/
    target: "[[Release/attrs-24.3.0]]"
  - declared: attrs >=17.3.0, written when 18.x was the newest
    source: https://pypi.org/project/aiohttp/3.5.4/
    target: "[[Release/attrs-25.3.0]]"
  - declared: attrs >=17.3.0, written when 18.x was the newest
    source: https://pypi.org/project/aiohttp/3.5.4/
    target: "[[Release/attrs-25.4.0]]"
  - declared: attrs >=17.3.0, written when 18.x was the newest
    source: https://pypi.org/project/aiohttp/3.5.4/
    target: "[[Release/attrs-26]]"
  - declared: typing-extensions >=3.6.5, written when 3.x was the newest
    source: https://pypi.org/project/aiohttp/3.5.4/
    target: "[[Release/typing-extensions-4.0]]"
  - declared: typing-extensions >=3.6.5, written when 3.x was the newest
    source: https://pypi.org/project/aiohttp/3.5.4/
    target: "[[Release/typing-extensions-4.1]]"
  - declared: typing-extensions >=3.6.5, written when 3.x was the newest
    source: https://pypi.org/project/aiohttp/3.5.4/
    target: "[[Release/typing-extensions-4.10]]"
  - declared: typing-extensions >=3.6.5, written when 3.x was the newest
    source: https://pypi.org/project/aiohttp/3.5.4/
    target: "[[Release/typing-extensions-4.11]]"
  - declared: typing-extensions >=3.6.5, written when 3.x was the newest
    source: https://pypi.org/project/aiohttp/3.5.4/
    target: "[[Release/typing-extensions-4.12]]"
  - declared: typing-extensions >=3.6.5, written when 3.x was the newest
    source: https://pypi.org/project/aiohttp/3.5.4/
    target: "[[Release/typing-extensions-4.13]]"
  - declared: typing-extensions >=3.6.5, written when 3.x was the newest
    source: https://pypi.org/project/aiohttp/3.5.4/
    target: "[[Release/typing-extensions-4.14]]"
  - declared: typing-extensions >=3.6.5, written when 3.x was the newest
    source: https://pypi.org/project/aiohttp/3.5.4/
    target: "[[Release/typing-extensions-4.15]]"
  - declared: typing-extensions >=3.6.5, written when 3.x was the newest
    source: https://pypi.org/project/aiohttp/3.5.4/
    target: "[[Release/typing-extensions-4.16]]"
  - declared: typing-extensions >=3.6.5, written when 3.x was the newest
    source: https://pypi.org/project/aiohttp/3.5.4/
    target: "[[Release/typing-extensions-4.2]]"
  - declared: typing-extensions >=3.6.5, written when 3.x was the newest
    source: https://pypi.org/project/aiohttp/3.5.4/
    target: "[[Release/typing-extensions-4.3]]"
  - declared: typing-extensions >=3.6.5, written when 3.x was the newest
    source: https://pypi.org/project/aiohttp/3.5.4/
    target: "[[Release/typing-extensions-4.4]]"
  - declared: typing-extensions >=3.6.5, written when 3.x was the newest
    source: https://pypi.org/project/aiohttp/3.5.4/
    target: "[[Release/typing-extensions-4.5]]"
  - declared: typing-extensions >=3.6.5, written when 3.x was the newest
    source: https://pypi.org/project/aiohttp/3.5.4/
    target: "[[Release/typing-extensions-4.6]]"
  - declared: typing-extensions >=3.6.5, written when 3.x was the newest
    source: https://pypi.org/project/aiohttp/3.5.4/
    target: "[[Release/typing-extensions-4.7]]"
  - declared: typing-extensions >=3.6.5, written when 3.x was the newest
    source: https://pypi.org/project/aiohttp/3.5.4/
    target: "[[Release/typing-extensions-4.8]]"
  - declared: typing-extensions >=3.6.5, written when 3.x was the newest
    source: https://pypi.org/project/aiohttp/3.5.4/
    target: "[[Release/typing-extensions-4.9]]"
---

aiohttp 3.5, latest patch 3.5.4, released 2018-12-22.
