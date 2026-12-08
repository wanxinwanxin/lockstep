---
type: Release
breaking: |-
  itsdangerous 2.1 removed its JSON Web Signature serializers (JSONWebSignatureSerializer, TimedJSONWebSignatureSerializer: use a JWT library such as Authlib) and itsdangerous.json, which Flask before 2.0 imports
breaking_source: https://itsdangerous.palletsprojects.com/en/stable/changes/#version-2-1-0
cycle: "2.1"
latest: 2.1.2
lts: false
name: itsdangerous-2.1
product: itsdangerous
registry_source: https://pypi.org/project/itsdangerous/2.1.2/
released:
  __type: date
  value: 2022-02-18
COMPATIBLE_WITH:
  - evidence: requires_python
    source: https://pypi.org/project/itsdangerous/2.1.2/
    target: "[[Release/python-3.10]]"
  - evidence: requires_python
    source: https://pypi.org/project/itsdangerous/2.1.2/
    target: "[[Release/python-3.11]]"
  - evidence: requires_python
    source: https://pypi.org/project/itsdangerous/2.1.2/
    target: "[[Release/python-3.12]]"
  - evidence: requires_python
    source: https://pypi.org/project/itsdangerous/2.1.2/
    target: "[[Release/python-3.13]]"
  - evidence: requires_python
    source: https://pypi.org/project/itsdangerous/2.1.2/
    target: "[[Release/python-3.14]]"
  - evidence: requires_python
    source: https://pypi.org/project/itsdangerous/2.1.2/
    target: "[[Release/python-3.15]]"
  - evidence: requires_python
    source: https://pypi.org/project/itsdangerous/2.1.2/
    target: "[[Release/python-3.7]]"
  - evidence: requires_python
    source: https://pypi.org/project/itsdangerous/2.1.2/
    target: "[[Release/python-3.8]]"
  - evidence: requires_python
    source: https://pypi.org/project/itsdangerous/2.1.2/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/itsdangerous-2.2]]"
RELEASE_OF:
  - "[[Product/itsdangerous]]"
REQUIRES:
  - evidence: requires_python
    source: https://pypi.org/project/itsdangerous/2.1.2/
    spec: Python 3.7–3.15
    target: "[[Product/python]]"
---

itsdangerous 2.1, latest patch 2.1.2, released 2022-02-18. Breaking release: itsdangerous 2.1 removed its JSON Web Signature serializers (JSONWebSignatureSerializer, TimedJSONWebSignatureSerializer: use a JWT library such as Authlib) and itsdangerous.json, which Flask before 2.0 imports (https://itsdangerous.palletsprojects.com/en/stable/changes/#version-2-1-0).
