---
type: Release
cycle: "1.4"
latest: 1.4.1
lts: false
name: charset-normalizer-1.4
needs:
  - cached-property<=1.5.2,>=1.3; python_version < "3.6"
product: charset-normalizer
registry_source: https://pypi.org/project/charset-normalizer/1.4.1/
released:
  __type: date
  value: 2021-05-21
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/charset-normalizer/1.4.1/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/charset-normalizer/1.4.1/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/charset-normalizer/1.4.1/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/charset-normalizer/1.4.1/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/charset-normalizer/1.4.1/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/charset-normalizer-2.0]]"
RELEASE_OF:
  - "[[Product/charset-normalizer]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/charset-normalizer/1.4.1/
    spec: Python 3.6–3.10
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.5, 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/charset-normalizer/1.4.1/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/charset-normalizer/1.4.1/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/charset-normalizer/1.4.1/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/charset-normalizer/1.4.1/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/charset-normalizer/1.4.1/
    target: "[[Release/python-3.15]]"
---

charset-normalizer 1.4, latest patch 1.4.1, released 2021-05-21.
