---
type: Release
cycle: "2.56"
latest: 2.56.3
lts: false
name: google-auth-2.56
product: google-auth
registry_source: https://pypi.org/project/google-auth/2.56.3/
released:
  __type: date
  value: 2026-07-13
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/google-auth/2.56.3/
    target: "[[Release/cryptography-38]]"
  - evidence: requires_dist
    source: https://pypi.org/project/google-auth/2.56.3/
    target: "[[Release/cryptography-39]]"
  - evidence: requires_dist
    source: https://pypi.org/project/google-auth/2.56.3/
    target: "[[Release/cryptography-40]]"
  - evidence: requires_dist
    source: https://pypi.org/project/google-auth/2.56.3/
    target: "[[Release/cryptography-41]]"
  - evidence: requires_dist
    source: https://pypi.org/project/google-auth/2.56.3/
    target: "[[Release/cryptography-42]]"
  - evidence: requires_dist
    source: https://pypi.org/project/google-auth/2.56.3/
    target: "[[Release/cryptography-43]]"
  - evidence: requires_dist
    source: https://pypi.org/project/google-auth/2.56.3/
    target: "[[Release/cryptography-44]]"
  - evidence: requires_dist
    source: https://pypi.org/project/google-auth/2.56.3/
    target: "[[Release/cryptography-45]]"
  - evidence: requires_dist
    source: https://pypi.org/project/google-auth/2.56.3/
    target: "[[Release/cryptography-46]]"
  - evidence: requires_dist
    source: https://pypi.org/project/google-auth/2.56.3/
    target: "[[Release/cryptography-47]]"
  - evidence: requires_dist
    source: https://pypi.org/project/google-auth/2.56.3/
    target: "[[Release/cryptography-48]]"
  - evidence: requires_dist
    source: https://pypi.org/project/google-auth/2.56.3/
    target: "[[Release/cryptography-49]]"
  - evidence: requires_dist
    source: https://pypi.org/project/google-auth/2.56.3/
    target: "[[Release/cryptography-50]]"
  - evidence: requires_dist
    source: https://pypi.org/project/google-auth/2.56.3/
    target: "[[Release/pyasn1-modules-0.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/google-auth/2.56.3/
    target: "[[Release/pyasn1-modules-0.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/google-auth/2.56.3/
    target: "[[Release/pyasn1-modules-0.4]]"
  - evidence: classifier
    source: https://pypi.org/project/google-auth/2.56.3/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/google-auth/2.56.3/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/google-auth/2.56.3/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/google-auth/2.56.3/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/google-auth/2.56.3/
    target: "[[Release/python-3.14]]"
NEXT:
  - "[[Release/google-auth-2.57]]"
RELEASE_OF:
  - "[[Product/google-auth]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/google-auth/2.56.3/
    spec: cryptography 38–50 (>=38.0.3 or >=41.0.5)
    target: "[[Product/cryptography]]"
  - evidence: requires_dist
    source: https://pypi.org/project/google-auth/2.56.3/
    spec: pyasn1-modules 0.2–0.4 (>=0.2.1)
    target: "[[Product/pyasn1-modules]]"
  - evidence: classifier
    source: https://pypi.org/project/google-auth/2.56.3/
    spec: Python 3.10–3.14
    target: "[[Product/python]]"
UNDECLARED:
  - declared: cryptography >=38.0.3 or >=41.0.5, written when 50.x was the newest
    source: https://pypi.org/project/google-auth/2.56.3/
    target: "[[Release/cryptography-51]]"
  - declared: Python 3.10, 3.11, 3.12, 3.13, 3.14
    source: https://pypi.org/project/google-auth/2.56.3/
    target: "[[Release/python-3.15]]"
---

google-auth 2.56, latest patch 2.56.3, released 2026-07-13.
