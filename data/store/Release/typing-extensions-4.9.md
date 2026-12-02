---
type: Release
cycle: "4.9"
latest: 4.9.0
lts: false
name: typing-extensions-4.9
product: typing-extensions
registry_source: https://pypi.org/project/typing-extensions/4.9.0/
released:
  __type: date
  value: 2023-12-10
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/typing-extensions/4.9.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/typing-extensions/4.9.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/typing-extensions/4.9.0/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/typing-extensions/4.9.0/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/typing-extensions/4.9.0/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/typing-extensions-4.10]]"
RELEASE_OF:
  - "[[Product/typing-extensions]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/typing-extensions/4.9.0/
    spec: Python 3.8–3.12
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/typing-extensions/4.9.0/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/typing-extensions/4.9.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/typing-extensions/4.9.0/
    target: "[[Release/python-3.15]]"
---

typing-extensions 4.9, latest patch 4.9.0, released 2023-12-10.
