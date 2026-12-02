---
type: Release
cycle: "3.6"
latest: 3.6.3
lts: false
name: aiohttp-3.6
needs:
  - async-timeout<4.0,>=3.0
  - chardet<4.0,>=2.0
  - idna-ssl>=1.0; python_version < "3.7"
product: aiohttp
registry_source: https://pypi.org/project/aiohttp/3.6.3/
released:
  __type: date
  value: 2019-09-06
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.6.3/
    target: "[[Release/attrs-17]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.6.3/
    target: "[[Release/attrs-18]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.6.3/
    target: "[[Release/attrs-19]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.6.3/
    target: "[[Release/attrs-20]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.6.3/
    target: "[[Release/attrs-21]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.6.3/
    target: "[[Release/attrs-22.1.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.6.3/
    target: "[[Release/attrs-22.2.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.6.3/
    target: "[[Release/attrs-23]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.6.3/
    target: "[[Release/attrs-24.2.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.6.3/
    target: "[[Release/attrs-24.3.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.6.3/
    target: "[[Release/attrs-25.3.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.6.3/
    target: "[[Release/attrs-25.4.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.6.3/
    target: "[[Release/attrs-26]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.6.3/
    target: "[[Release/multidict-4.5.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.6.3/
    target: "[[Release/multidict-4.7.6]]"
  - evidence: wheel
    source: https://pypi.org/project/aiohttp/3.6.3/
    target: "[[Release/python-3.6]]"
  - evidence: wheel
    source: https://pypi.org/project/aiohttp/3.6.3/
    target: "[[Release/python-3.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.6.3/
    target: "[[Release/typing-extensions-3.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.6.3/
    target: "[[Release/typing-extensions-3.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.6.3/
    target: "[[Release/typing-extensions-3.7.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.6.3/
    target: "[[Release/typing-extensions-3.7.4.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.6.3/
    target: "[[Release/typing-extensions-4.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.6.3/
    target: "[[Release/typing-extensions-4.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.6.3/
    target: "[[Release/typing-extensions-4.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.6.3/
    target: "[[Release/typing-extensions-4.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.6.3/
    target: "[[Release/typing-extensions-4.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.6.3/
    target: "[[Release/typing-extensions-4.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.6.3/
    target: "[[Release/typing-extensions-4.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.6.3/
    target: "[[Release/typing-extensions-4.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.6.3/
    target: "[[Release/typing-extensions-4.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.6.3/
    target: "[[Release/typing-extensions-4.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.6.3/
    target: "[[Release/typing-extensions-4.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.6.3/
    target: "[[Release/typing-extensions-4.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.6.3/
    target: "[[Release/typing-extensions-4.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.6.3/
    target: "[[Release/typing-extensions-4.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.6.3/
    target: "[[Release/typing-extensions-4.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.6.3/
    target: "[[Release/typing-extensions-4.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.6.3/
    target: "[[Release/typing-extensions-4.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.6.3/
    target: "[[Release/yarl-1.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.6.3/
    target: "[[Release/yarl-1.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.6.3/
    target: "[[Release/yarl-1.2.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.6.3/
    target: "[[Release/yarl-1.2.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.6.3/
    target: "[[Release/yarl-1.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.6.3/
    target: "[[Release/yarl-1.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.6.3/
    target: "[[Release/yarl-1.5]]"
NEXT:
  - "[[Release/aiohttp-3.7]]"
RELEASE_OF:
  - "[[Product/aiohttp]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.6.3/
    spec: attrs 17–26 (>=17.3.0)
    target: "[[Product/attrs]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.6.3/
    spec: multidict 4.5.2–4.7.6 (<5.0,>=4.5)
    target: "[[Product/multidict]]"
  - evidence: wheel
    source: https://pypi.org/project/aiohttp/3.6.3/
    spec: Python 3.6–3.7
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.6.3/
    spec: typing-extensions 3.6–4.16 (>=3.6.5)
    target: "[[Product/typing-extensions]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.6.3/
    spec: yarl 1.0–1.5 (<1.6.0,>=1.0)
    target: "[[Product/yarl]]"
---

aiohttp 3.6, latest patch 3.6.3, released 2019-09-06.
