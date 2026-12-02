---
type: Release
cycle: "0.21"
latest: 0.21.3
lts: false
name: httpx-0.21
needs:
  - async-generator; python_version < "3.7"
  - rfc3986<2,>=1.3
product: httpx
registry_source: https://pypi.org/project/httpx/0.21.3/
released:
  __type: date
  value: 2021-11-15
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/httpx/0.21.3/
    target: "[[Release/certifi-2017]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpx/0.21.3/
    target: "[[Release/certifi-2018]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpx/0.21.3/
    target: "[[Release/certifi-2019]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpx/0.21.3/
    target: "[[Release/certifi-2020]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpx/0.21.3/
    target: "[[Release/certifi-2021]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpx/0.21.3/
    target: "[[Release/certifi-2022]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpx/0.21.3/
    target: "[[Release/certifi-2023]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpx/0.21.3/
    target: "[[Release/certifi-2024]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpx/0.21.3/
    target: "[[Release/certifi-2025.11.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpx/0.21.3/
    target: "[[Release/certifi-2025.4.26]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpx/0.21.3/
    target: "[[Release/certifi-2026]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpx/0.21.3/
    target: "[[Release/charset-normalizer-0.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpx/0.21.3/
    target: "[[Release/charset-normalizer-0.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpx/0.21.3/
    target: "[[Release/charset-normalizer-0.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpx/0.21.3/
    target: "[[Release/charset-normalizer-1.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpx/0.21.3/
    target: "[[Release/charset-normalizer-1.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpx/0.21.3/
    target: "[[Release/charset-normalizer-1.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpx/0.21.3/
    target: "[[Release/charset-normalizer-1.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpx/0.21.3/
    target: "[[Release/charset-normalizer-1.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpx/0.21.3/
    target: "[[Release/charset-normalizer-2.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpx/0.21.3/
    target: "[[Release/charset-normalizer-2.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpx/0.21.3/
    target: "[[Release/httpcore-0.14]]"
  - evidence: classifier
    source: https://pypi.org/project/httpx/0.21.3/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/httpx/0.21.3/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/httpx/0.21.3/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/httpx/0.21.3/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/httpx/0.21.3/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpx/0.21.3/
    target: "[[Release/sniffio-0.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpx/0.21.3/
    target: "[[Release/sniffio-1.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpx/0.21.3/
    target: "[[Release/sniffio-1.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpx/0.21.3/
    target: "[[Release/sniffio-1.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpx/0.21.3/
    target: "[[Release/sniffio-1.3]]"
NEXT:
  - "[[Release/httpx-0.22]]"
RELEASE_OF:
  - "[[Product/httpx]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/httpx/0.21.3/
    spec: certifi 2017–2026 (any)
    target: "[[Product/certifi]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpx/0.21.3/
    spec: charset-normalizer 0.1–2.1 (any)
    target: "[[Product/charset-normalizer]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpx/0.21.3/
    spec: httpcore 0.14 (<0.15.0,>=0.14.0)
    target: "[[Product/httpcore]]"
  - evidence: classifier
    source: https://pypi.org/project/httpx/0.21.3/
    spec: Python 3.6–3.10
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpx/0.21.3/
    spec: sniffio 0.0–1.3 (any)
    target: "[[Product/sniffio]]"
UNDECLARED:
  - declared: charset-normalizer any, written when 2.x was the newest
    source: https://pypi.org/project/httpx/0.21.3/
    target: "[[Release/charset-normalizer-3.0]]"
  - declared: charset-normalizer any, written when 2.x was the newest
    source: https://pypi.org/project/httpx/0.21.3/
    target: "[[Release/charset-normalizer-3.1]]"
  - declared: charset-normalizer any, written when 2.x was the newest
    source: https://pypi.org/project/httpx/0.21.3/
    target: "[[Release/charset-normalizer-3.2]]"
  - declared: charset-normalizer any, written when 2.x was the newest
    source: https://pypi.org/project/httpx/0.21.3/
    target: "[[Release/charset-normalizer-3.3]]"
  - declared: charset-normalizer any, written when 2.x was the newest
    source: https://pypi.org/project/httpx/0.21.3/
    target: "[[Release/charset-normalizer-3.4.2]]"
  - declared: charset-normalizer any, written when 2.x was the newest
    source: https://pypi.org/project/httpx/0.21.3/
    target: "[[Release/charset-normalizer-3.4.7]]"
  - declared: charset-normalizer any, written when 2.x was the newest
    source: https://pypi.org/project/httpx/0.21.3/
    target: "[[Release/charset-normalizer-3.4.9]]"
  - declared: charset-normalizer any, written when 2.x was the newest
    source: https://pypi.org/project/httpx/0.21.3/
    target: "[[Release/charset-normalizer-3.5]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/httpx/0.21.3/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/httpx/0.21.3/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/httpx/0.21.3/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/httpx/0.21.3/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/httpx/0.21.3/
    target: "[[Release/python-3.15]]"
---

httpx 0.21, latest patch 0.21.3, released 2021-11-15.
