---
type: Release
breaking: urllib3 2.0 removed Retry's method_whitelist, HTTPResponse.from_httplib and the App Engine integration, and needs OpenSSL 1.1.1 or later
breaking_source: https://urllib3.readthedocs.io/en/stable/v2-migration-guide.html
cycle: "2.0"
latest: 2.0.7
lts: false
name: urllib3-2.0
product: urllib3
registry_source: https://pypi.org/project/urllib3/2.0.7/
released:
  __type: date
  value: 2023-05-03
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/urllib3/2.0.7/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/urllib3/2.0.7/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/urllib3/2.0.7/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/urllib3/2.0.7/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/urllib3/2.0.7/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/urllib3/2.0.7/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/urllib3-2.1]]"
RELEASE_OF:
  - "[[Product/urllib3]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/urllib3/2.0.7/
    spec: Python 3.7–3.12
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/urllib3/2.0.7/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/urllib3/2.0.7/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/urllib3/2.0.7/
    target: "[[Release/python-3.15]]"
---

urllib3 2.0, latest patch 2.0.7, released 2023-05-03. Breaking release: urllib3 2.0 removed Retry's method_whitelist, HTTPResponse.from_httplib and the App Engine integration, and needs OpenSSL 1.1.1 or later (https://urllib3.readthedocs.io/en/stable/v2-migration-guide.html).
