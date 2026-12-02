---
type: Release
cycle: 4.23.0
latest: 4.23.0
lts: false
name: jsonschema-4.23.0
needs:
  - importlib-resources>=1.4.0; python_version < "3.9"
  - jsonschema-specifications>=2023.03.6
  - pkgutil-resolve-name>=1.3.10; python_version < "3.9"
  - referencing>=0.28.4
  - rpds-py>=0.7.1
product: jsonschema
registry_source: https://pypi.org/project/jsonschema/4.23.0/
released:
  __type: date
  value: 2023-07-06
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/jsonschema/4.23.0/
    target: "[[Release/attrs-22.2.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/jsonschema/4.23.0/
    target: "[[Release/attrs-23]]"
  - evidence: classifier
    source: https://pypi.org/project/jsonschema/4.23.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/jsonschema/4.23.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/jsonschema/4.23.0/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/jsonschema/4.23.0/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/jsonschema/4.23.0/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/jsonschema/4.23.0/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/jsonschema-4.25.1]]"
RELEASE_OF:
  - "[[Product/jsonschema]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/jsonschema/4.23.0/
    spec: attrs 22.2.0–23 (>=22.2.0)
    target: "[[Product/attrs]]"
  - evidence: classifier
    source: https://pypi.org/project/jsonschema/4.23.0/
    spec: Python 3.8–3.13
    target: "[[Product/python]]"
UNDECLARED:
  - declared: attrs >=22.2.0, written when 23.x was the newest
    source: https://pypi.org/project/jsonschema/4.23.0/
    target: "[[Release/attrs-24.2.0]]"
  - declared: attrs >=22.2.0, written when 23.x was the newest
    source: https://pypi.org/project/jsonschema/4.23.0/
    target: "[[Release/attrs-24.3.0]]"
  - declared: attrs >=22.2.0, written when 23.x was the newest
    source: https://pypi.org/project/jsonschema/4.23.0/
    target: "[[Release/attrs-25.3.0]]"
  - declared: attrs >=22.2.0, written when 23.x was the newest
    source: https://pypi.org/project/jsonschema/4.23.0/
    target: "[[Release/attrs-25.4.0]]"
  - declared: attrs >=22.2.0, written when 23.x was the newest
    source: https://pypi.org/project/jsonschema/4.23.0/
    target: "[[Release/attrs-26]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/jsonschema/4.23.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/jsonschema/4.23.0/
    target: "[[Release/python-3.15]]"
---

jsonschema 4.23.0, latest patch 4.23.0, released 2023-07-06.
