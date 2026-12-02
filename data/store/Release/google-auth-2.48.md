---
type: Release
cycle: "2.48"
latest: 2.48.0
lts: false
name: google-auth-2.48
needs:
  - rsa<5,>=3.1.4
product: google-auth
registry_source: https://pypi.org/project/google-auth/2.48.0/
released:
  __type: date
  value: 2026-01-26
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/google-auth/2.48.0/
    target: "[[Release/cryptography-38]]"
  - evidence: requires_dist
    source: https://pypi.org/project/google-auth/2.48.0/
    target: "[[Release/cryptography-39]]"
  - evidence: requires_dist
    source: https://pypi.org/project/google-auth/2.48.0/
    target: "[[Release/cryptography-40]]"
  - evidence: requires_dist
    source: https://pypi.org/project/google-auth/2.48.0/
    target: "[[Release/cryptography-41]]"
  - evidence: requires_dist
    source: https://pypi.org/project/google-auth/2.48.0/
    target: "[[Release/cryptography-42]]"
  - evidence: requires_dist
    source: https://pypi.org/project/google-auth/2.48.0/
    target: "[[Release/cryptography-43]]"
  - evidence: requires_dist
    source: https://pypi.org/project/google-auth/2.48.0/
    target: "[[Release/cryptography-44]]"
  - evidence: requires_dist
    source: https://pypi.org/project/google-auth/2.48.0/
    target: "[[Release/cryptography-45]]"
  - evidence: requires_dist
    source: https://pypi.org/project/google-auth/2.48.0/
    target: "[[Release/cryptography-46]]"
  - evidence: requires_dist
    source: https://pypi.org/project/google-auth/2.48.0/
    target: "[[Release/pyasn1-modules-0.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/google-auth/2.48.0/
    target: "[[Release/pyasn1-modules-0.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/google-auth/2.48.0/
    target: "[[Release/pyasn1-modules-0.4]]"
  - evidence: classifier
    source: https://pypi.org/project/google-auth/2.48.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/google-auth/2.48.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/google-auth/2.48.0/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/google-auth/2.48.0/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/google-auth/2.48.0/
    target: "[[Release/python-3.14]]"
  - evidence: classifier
    source: https://pypi.org/project/google-auth/2.48.0/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/google-auth/2.48.0/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/google-auth-2.49]]"
RELEASE_OF:
  - "[[Product/google-auth]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/google-auth/2.48.0/
    spec: cryptography 38–46 (>=38.0.3)
    target: "[[Product/cryptography]]"
  - evidence: requires_dist
    source: https://pypi.org/project/google-auth/2.48.0/
    spec: pyasn1-modules 0.2–0.4 (>=0.2.1)
    target: "[[Product/pyasn1-modules]]"
  - evidence: classifier
    source: https://pypi.org/project/google-auth/2.48.0/
    spec: Python 3.8–3.14
    target: "[[Product/python]]"
UNDECLARED:
  - declared: cryptography >=38.0.3, written when 46.x was the newest
    source: https://pypi.org/project/google-auth/2.48.0/
    target: "[[Release/cryptography-47]]"
  - declared: cryptography >=38.0.3, written when 46.x was the newest
    source: https://pypi.org/project/google-auth/2.48.0/
    target: "[[Release/cryptography-48]]"
  - declared: cryptography >=38.0.3, written when 46.x was the newest
    source: https://pypi.org/project/google-auth/2.48.0/
    target: "[[Release/cryptography-49]]"
  - declared: cryptography >=38.0.3, written when 46.x was the newest
    source: https://pypi.org/project/google-auth/2.48.0/
    target: "[[Release/cryptography-50]]"
  - declared: cryptography >=38.0.3, written when 46.x was the newest
    source: https://pypi.org/project/google-auth/2.48.0/
    target: "[[Release/cryptography-51]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12, 3.13, 3.14
    source: https://pypi.org/project/google-auth/2.48.0/
    target: "[[Release/python-3.15]]"
---

google-auth 2.48, latest patch 2.48.0, released 2026-01-26.
