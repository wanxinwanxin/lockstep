---
type: Release
cycle: "2.25"
latest: 2.25.1
lts: false
name: requests-2.25
needs:
  - chardet<5,>=3.0.2
product: requests
registry_source: https://pypi.org/project/requests/2.25.1/
released:
  __type: date
  value: 2020-11-11
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/requests/2.25.1/
    target: "[[Release/certifi-2017]]"
  - evidence: requires_dist
    source: https://pypi.org/project/requests/2.25.1/
    target: "[[Release/certifi-2018]]"
  - evidence: requires_dist
    source: https://pypi.org/project/requests/2.25.1/
    target: "[[Release/certifi-2019]]"
  - evidence: requires_dist
    source: https://pypi.org/project/requests/2.25.1/
    target: "[[Release/certifi-2020]]"
  - evidence: requires_dist
    source: https://pypi.org/project/requests/2.25.1/
    target: "[[Release/certifi-2021]]"
  - evidence: requires_dist
    source: https://pypi.org/project/requests/2.25.1/
    target: "[[Release/certifi-2022]]"
  - evidence: requires_dist
    source: https://pypi.org/project/requests/2.25.1/
    target: "[[Release/certifi-2023]]"
  - evidence: requires_dist
    source: https://pypi.org/project/requests/2.25.1/
    target: "[[Release/certifi-2024]]"
  - evidence: requires_dist
    source: https://pypi.org/project/requests/2.25.1/
    target: "[[Release/certifi-2025.11.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/requests/2.25.1/
    target: "[[Release/certifi-2025.4.26]]"
  - evidence: requires_dist
    source: https://pypi.org/project/requests/2.25.1/
    target: "[[Release/certifi-2026]]"
  - evidence: requires_dist
    source: https://pypi.org/project/requests/2.25.1/
    target: "[[Release/idna-2.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/requests/2.25.1/
    target: "[[Release/idna-2.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/requests/2.25.1/
    target: "[[Release/idna-2.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/requests/2.25.1/
    target: "[[Release/idna-2.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/requests/2.25.1/
    target: "[[Release/idna-2.9]]"
  - evidence: classifier
    source: https://pypi.org/project/requests/2.25.1/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/requests/2.25.1/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/requests/2.25.1/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/requests/2.25.1/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/requests/2.25.1/
    target: "[[Release/urllib3-1.22]]"
  - evidence: requires_dist
    source: https://pypi.org/project/requests/2.25.1/
    target: "[[Release/urllib3-1.23]]"
  - evidence: requires_dist
    source: https://pypi.org/project/requests/2.25.1/
    target: "[[Release/urllib3-1.24]]"
  - evidence: requires_dist
    source: https://pypi.org/project/requests/2.25.1/
    target: "[[Release/urllib3-1.25.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/requests/2.25.1/
    target: "[[Release/urllib3-1.25.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/requests/2.25.1/
    target: "[[Release/urllib3-1.26.20]]"
  - evidence: requires_dist
    source: https://pypi.org/project/requests/2.25.1/
    target: "[[Release/urllib3-1.26.9]]"
NEXT:
  - "[[Release/requests-2.26]]"
RELEASE_OF:
  - "[[Product/requests]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/requests/2.25.1/
    spec: certifi 2017–2026 (>=2017.4.17)
    target: "[[Product/certifi]]"
  - evidence: requires_dist
    source: https://pypi.org/project/requests/2.25.1/
    spec: idna 2.6–2.10 (<3,>=2.5)
    target: "[[Product/idna]]"
  - evidence: classifier
    source: https://pypi.org/project/requests/2.25.1/
    spec: Python 3.6–3.9
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/requests/2.25.1/
    spec: urllib3 1.22–1.26.20 (<1.27,>=1.21.1)
    target: "[[Product/urllib3]]"
UNDECLARED:
  - declared: Python 3.5, 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/requests/2.25.1/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/requests/2.25.1/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/requests/2.25.1/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/requests/2.25.1/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/requests/2.25.1/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/requests/2.25.1/
    target: "[[Release/python-3.15]]"
---

Requests 2.25, latest patch 2.25.1, released 2020-11-11.
