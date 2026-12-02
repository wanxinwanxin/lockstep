---
type: Release
cycle: "3.10"
latest: 3.10.0.2
lts: false
name: typing-extensions-3.10
needs:
  - typing>=3.7.4; python_version < "3.5"
product: typing-extensions
registry_source: https://pypi.org/project/typing-extensions/3.10.0.2/
released:
  __type: date
  value: 2021-05-01
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/typing-extensions/3.10.0.2/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/typing-extensions/3.10.0.2/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/typing-extensions/3.10.0.2/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/typing-extensions/3.10.0.2/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/typing-extensions/3.10.0.2/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/typing-extensions-4.0]]"
RELEASE_OF:
  - "[[Product/typing-extensions]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/typing-extensions/3.10.0.2/
    spec: Python 3.6–3.10
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.4, 3.5, 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/typing-extensions/3.10.0.2/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/typing-extensions/3.10.0.2/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/typing-extensions/3.10.0.2/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/typing-extensions/3.10.0.2/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/typing-extensions/3.10.0.2/
    target: "[[Release/python-3.15]]"
---

typing-extensions 3.10, latest patch 3.10.0.2, released 2021-05-01.
