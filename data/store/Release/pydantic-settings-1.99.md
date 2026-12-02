---
type: Release
cycle: "1.99"
latest: "1.99"
lts: false
name: pydantic-settings-1.99
product: pydantic-settings
registry_source: https://pypi.org/project/pydantic-settings/1.99/
released:
  __type: date
  value: 2023-04-24
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/pydantic-settings/1.99/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/pydantic-settings/1.99/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/pydantic-settings/1.99/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/pydantic-settings/1.99/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/pydantic-settings/1.99/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pydantic-settings/1.99/
    target: "[[Release/python-dotenv-0.21]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pydantic-settings/1.99/
    target: "[[Release/python-dotenv-1.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pydantic-settings/1.99/
    target: "[[Release/python-dotenv-1.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pydantic-settings/1.99/
    target: "[[Release/python-dotenv-1.2.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pydantic-settings/1.99/
    target: "[[Release/python-dotenv-1.2.4]]"
NEXT:
  - "[[Release/pydantic-settings-2.0]]"
RELEASE_OF:
  - "[[Product/pydantic-settings]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/pydantic-settings/1.99/
    spec: pydantic none (==v2.0a3)
    target: "[[Product/pydantic]]"
  - evidence: classifier
    source: https://pypi.org/project/pydantic-settings/1.99/
    spec: Python 3.7–3.11
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pydantic-settings/1.99/
    spec: python-dotenv 0.21–1.2.4 (>=0.21.0)
    target: "[[Product/python-dotenv]]"
UNDECLARED:
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/pydantic-settings/1.99/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/pydantic-settings/1.99/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/pydantic-settings/1.99/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/pydantic-settings/1.99/
    target: "[[Release/python-3.15]]"
---

pydantic-settings 1.99, latest patch 1.99, released 2023-04-24.
