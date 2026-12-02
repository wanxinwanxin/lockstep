---
type: Release
cycle: "0.18"
latest: 0.18.2
lts: false
name: httpx-0.18
needs:
  - async-generator; python_version < "3.7"
  - rfc3986<2,>=1.3
product: httpx
registry_source: https://pypi.org/project/httpx/0.18.2/
released:
  __type: date
  value: 2021-04-27
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/httpx/0.18.2/
    target: "[[Release/certifi-2017]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpx/0.18.2/
    target: "[[Release/certifi-2018]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpx/0.18.2/
    target: "[[Release/certifi-2019]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpx/0.18.2/
    target: "[[Release/certifi-2020]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpx/0.18.2/
    target: "[[Release/certifi-2021]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpx/0.18.2/
    target: "[[Release/certifi-2022]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpx/0.18.2/
    target: "[[Release/certifi-2023]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpx/0.18.2/
    target: "[[Release/certifi-2024]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpx/0.18.2/
    target: "[[Release/certifi-2025.11.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpx/0.18.2/
    target: "[[Release/certifi-2025.4.26]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpx/0.18.2/
    target: "[[Release/certifi-2026]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpx/0.18.2/
    target: "[[Release/httpcore-0.13]]"
  - evidence: classifier
    source: https://pypi.org/project/httpx/0.18.2/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/httpx/0.18.2/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/httpx/0.18.2/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/httpx/0.18.2/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpx/0.18.2/
    target: "[[Release/sniffio-0.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpx/0.18.2/
    target: "[[Release/sniffio-1.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpx/0.18.2/
    target: "[[Release/sniffio-1.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpx/0.18.2/
    target: "[[Release/sniffio-1.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpx/0.18.2/
    target: "[[Release/sniffio-1.3]]"
NEXT:
  - "[[Release/httpx-0.19]]"
RELEASE_OF:
  - "[[Product/httpx]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/httpx/0.18.2/
    spec: certifi 2017–2026 (any)
    target: "[[Product/certifi]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpx/0.18.2/
    spec: httpcore 0.13 (<0.14.0,>=0.13.3)
    target: "[[Product/httpcore]]"
  - evidence: classifier
    source: https://pypi.org/project/httpx/0.18.2/
    spec: Python 3.6–3.9
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpx/0.18.2/
    spec: sniffio 0.0–1.3 (any)
    target: "[[Product/sniffio]]"
UNDECLARED:
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/httpx/0.18.2/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/httpx/0.18.2/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/httpx/0.18.2/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/httpx/0.18.2/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/httpx/0.18.2/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/httpx/0.18.2/
    target: "[[Release/python-3.15]]"
---

httpx 0.18, latest patch 0.18.2, released 2021-04-27.
