---
type: Release
cycle: "3.8"
latest: 3.8.6
lts: false
name: aiohttp-3.8
needs:
  - async-timeout<5.0,>=4.0.0a3
  - asynctest==0.13.0; python_version < "3.8"
  - idna-ssl>=1.0; python_version < "3.7"
product: aiohttp
registry_source: https://pypi.org/project/aiohttp/3.8.6/
released:
  __type: date
  value: 2021-10-31
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/aiosignal-1.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/aiosignal-1.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/aiosignal-1.3.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/aiosignal-1.3.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/aiosignal-1.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/attrs-17]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/attrs-18]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/attrs-19]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/attrs-20]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/attrs-21]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/attrs-22.1.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/attrs-22.2.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/attrs-23]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/charset-normalizer-2.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/charset-normalizer-2.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/charset-normalizer-3.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/charset-normalizer-3.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/charset-normalizer-3.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/charset-normalizer-3.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/charset-normalizer-3.4.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/charset-normalizer-3.4.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/charset-normalizer-3.4.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/charset-normalizer-3.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/frozenlist-1.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/frozenlist-1.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/frozenlist-1.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/frozenlist-1.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/frozenlist-1.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/frozenlist-1.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/frozenlist-1.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/frozenlist-1.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/multidict-4.5.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/multidict-4.7.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/multidict-5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/multidict-6.0.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/multidict-6.1.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/multidict-6.7.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/multidict-6.9.1]]"
  - evidence: wheel
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/python-3.10]]"
  - evidence: wheel
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/python-3.11]]"
  - evidence: wheel
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/python-3.6]]"
  - evidence: wheel
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/python-3.7]]"
  - evidence: wheel
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/python-3.8]]"
  - evidence: wheel
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/typing-extensions-3.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/typing-extensions-3.7.4.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/typing-extensions-4.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/typing-extensions-4.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/typing-extensions-4.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/typing-extensions-4.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/typing-extensions-4.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/typing-extensions-4.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/typing-extensions-4.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/typing-extensions-4.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/typing-extensions-4.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/typing-extensions-4.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/typing-extensions-4.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/typing-extensions-4.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/typing-extensions-4.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/typing-extensions-4.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/typing-extensions-4.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/typing-extensions-4.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/typing-extensions-4.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/yarl-1.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/yarl-1.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/yarl-1.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/yarl-1.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/yarl-1.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/yarl-1.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/yarl-1.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/yarl-1.15.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/yarl-1.15.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/yarl-1.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/yarl-1.17]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/yarl-1.18]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/yarl-1.19]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/yarl-1.2.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/yarl-1.2.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/yarl-1.20]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/yarl-1.21]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/yarl-1.22]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/yarl-1.23]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/yarl-1.24]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/yarl-1.25]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/yarl-1.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/yarl-1.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/yarl-1.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/yarl-1.6.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/yarl-1.6.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/yarl-1.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/yarl-1.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/yarl-1.9.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/yarl-1.9.4]]"
NEXT:
  - "[[Release/aiohttp-3.9]]"
RELEASE_OF:
  - "[[Product/aiohttp]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    spec: aiosignal 1.1–1.4 (>=1.1.2)
    target: "[[Product/aiosignal]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    spec: attrs 17–23 (>=17.3.0)
    target: "[[Product/attrs]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    spec: charset-normalizer 2.0–3.5 (<4.0,>=2.0)
    target: "[[Product/charset-normalizer]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    spec: frozenlist 1.1–1.8 (>=1.1.1)
    target: "[[Product/frozenlist]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    spec: multidict 4.5.2–6.9.1 (<7.0,>=4.5)
    target: "[[Product/multidict]]"
  - evidence: wheel
    source: https://pypi.org/project/aiohttp/3.8.6/
    spec: Python 3.6–3.11
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    spec: typing-extensions 3.7.4.3–4.16 (>=3.7.4)
    target: "[[Product/typing-extensions]]"
  - evidence: requires_dist
    source: https://pypi.org/project/aiohttp/3.8.6/
    spec: yarl 1.0–1.25 (<2.0,>=1.0)
    target: "[[Product/yarl]]"
UNDECLARED:
  - declared: attrs >=17.3.0, written when 23.x was the newest
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/attrs-24.2.0]]"
  - declared: attrs >=17.3.0, written when 23.x was the newest
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/attrs-24.3.0]]"
  - declared: attrs >=17.3.0, written when 23.x was the newest
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/attrs-25.3.0]]"
  - declared: attrs >=17.3.0, written when 23.x was the newest
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/attrs-25.4.0]]"
  - declared: attrs >=17.3.0, written when 23.x was the newest
    source: https://pypi.org/project/aiohttp/3.8.6/
    target: "[[Release/attrs-26]]"
---

aiohttp 3.8, latest patch 3.8.6, released 2021-10-31.
