---
type: Release
cycle: "4.13"
latest: 4.13.2
lts: false
name: typing-extensions-4.13
product: typing-extensions
registry_source: https://pypi.org/project/typing-extensions/4.13.2/
released:
  __type: date
  value: 2025-03-26
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/typing-extensions/4.13.2/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/typing-extensions/4.13.2/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/typing-extensions/4.13.2/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/typing-extensions/4.13.2/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/typing-extensions/4.13.2/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/typing-extensions/4.13.2/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/typing-extensions-4.14]]"
RELEASE_OF:
  - "[[Product/typing-extensions]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/typing-extensions/4.13.2/
    spec: Python 3.8–3.13
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/typing-extensions/4.13.2/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/typing-extensions/4.13.2/
    target: "[[Release/python-3.15]]"
---

typing-extensions 4.13, latest patch 4.13.2, released 2025-03-26.
