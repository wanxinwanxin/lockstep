---
type: Release
cycle: "0.12"
latest: 0.12.1
lts: false
name: httpx-0.12
needs:
  - chardet==3.*
  - h2==3.*
  - rfc3986<2,>=1.3
product: httpx
registry_source: https://pypi.org/project/httpx/0.12.1/
released:
  __type: date
  value: 2020-03-09
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/httpx/0.12.1/
    target: "[[Release/certifi-2017]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpx/0.12.1/
    target: "[[Release/certifi-2018]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpx/0.12.1/
    target: "[[Release/certifi-2019]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpx/0.12.1/
    target: "[[Release/certifi-2020]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpx/0.12.1/
    target: "[[Release/certifi-2021]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpx/0.12.1/
    target: "[[Release/certifi-2022]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpx/0.12.1/
    target: "[[Release/certifi-2023]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpx/0.12.1/
    target: "[[Release/certifi-2024]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpx/0.12.1/
    target: "[[Release/certifi-2025.11.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpx/0.12.1/
    target: "[[Release/certifi-2025.4.26]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpx/0.12.1/
    target: "[[Release/certifi-2026]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpx/0.12.1/
    target: "[[Release/h11-0.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpx/0.12.1/
    target: "[[Release/h11-0.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpx/0.12.1/
    target: "[[Release/idna-2.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpx/0.12.1/
    target: "[[Release/idna-2.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpx/0.12.1/
    target: "[[Release/idna-2.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpx/0.12.1/
    target: "[[Release/idna-2.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpx/0.12.1/
    target: "[[Release/idna-2.9]]"
  - evidence: classifier
    source: https://pypi.org/project/httpx/0.12.1/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/httpx/0.12.1/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/httpx/0.12.1/
    target: "[[Release/python-3.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpx/0.12.1/
    target: "[[Release/sniffio-1.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpx/0.12.1/
    target: "[[Release/sniffio-1.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpx/0.12.1/
    target: "[[Release/sniffio-1.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpx/0.12.1/
    target: "[[Release/sniffio-1.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpx/0.12.1/
    target: "[[Release/urllib3-1.22]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpx/0.12.1/
    target: "[[Release/urllib3-1.23]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpx/0.12.1/
    target: "[[Release/urllib3-1.24]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpx/0.12.1/
    target: "[[Release/urllib3-1.25.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpx/0.12.1/
    target: "[[Release/urllib3-1.25.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpx/0.12.1/
    target: "[[Release/urllib3-1.26.20]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpx/0.12.1/
    target: "[[Release/urllib3-1.26.9]]"
NEXT:
  - "[[Release/httpx-0.13]]"
RELEASE_OF:
  - "[[Product/httpx]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/httpx/0.12.1/
    spec: certifi 2017–2026 (any)
    target: "[[Product/certifi]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpx/0.12.1/
    spec: h11 0.8–0.9 (<0.10,>=0.8)
    target: "[[Product/h11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpx/0.12.1/
    spec: idna 2.6–2.10 (==2.*)
    target: "[[Product/idna]]"
  - evidence: classifier
    source: https://pypi.org/project/httpx/0.12.1/
    spec: Python 3.6–3.8
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpx/0.12.1/
    spec: sniffio 1.0–1.3 (==1.*)
    target: "[[Product/sniffio]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpx/0.12.1/
    spec: urllib3 1.22–1.26.20 (==1.*)
    target: "[[Product/urllib3]]"
UNDECLARED:
  - declared: Python 3.6, 3.7, 3.8
    source: https://pypi.org/project/httpx/0.12.1/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.6, 3.7, 3.8
    source: https://pypi.org/project/httpx/0.12.1/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.6, 3.7, 3.8
    source: https://pypi.org/project/httpx/0.12.1/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.6, 3.7, 3.8
    source: https://pypi.org/project/httpx/0.12.1/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.6, 3.7, 3.8
    source: https://pypi.org/project/httpx/0.12.1/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.6, 3.7, 3.8
    source: https://pypi.org/project/httpx/0.12.1/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.6, 3.7, 3.8
    source: https://pypi.org/project/httpx/0.12.1/
    target: "[[Release/python-3.9]]"
---

httpx 0.12, latest patch 0.12.1, released 2020-03-09.
