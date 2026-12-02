---
type: Release
cycle: 1.14.1
latest: 1.14.1
lts: false
name: mypy-1.14.1
needs:
  - mypy-extensions>=1.0.0
  - tomli>=1.1.0; python_version < "3.11"
product: mypy
registry_source: https://pypi.org/project/mypy/1.14.1/
released:
  __type: date
  value: 2023-08-10
COMPATIBLE_WITH:
  - evidence: wheel
    source: https://pypi.org/project/mypy/1.14.1/
    target: "[[Release/python-3.10]]"
  - evidence: wheel
    source: https://pypi.org/project/mypy/1.14.1/
    target: "[[Release/python-3.11]]"
  - evidence: wheel
    source: https://pypi.org/project/mypy/1.14.1/
    target: "[[Release/python-3.12]]"
  - evidence: wheel
    source: https://pypi.org/project/mypy/1.14.1/
    target: "[[Release/python-3.13]]"
  - evidence: wheel
    source: https://pypi.org/project/mypy/1.14.1/
    target: "[[Release/python-3.8]]"
  - evidence: wheel
    source: https://pypi.org/project/mypy/1.14.1/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mypy/1.14.1/
    target: "[[Release/typing-extensions-4.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mypy/1.14.1/
    target: "[[Release/typing-extensions-4.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mypy/1.14.1/
    target: "[[Release/typing-extensions-4.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mypy/1.14.1/
    target: "[[Release/typing-extensions-4.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mypy/1.14.1/
    target: "[[Release/typing-extensions-4.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mypy/1.14.1/
    target: "[[Release/typing-extensions-4.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mypy/1.14.1/
    target: "[[Release/typing-extensions-4.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mypy/1.14.1/
    target: "[[Release/typing-extensions-4.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mypy/1.14.1/
    target: "[[Release/typing-extensions-4.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mypy/1.14.1/
    target: "[[Release/typing-extensions-4.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mypy/1.14.1/
    target: "[[Release/typing-extensions-4.9]]"
NEXT:
  - "[[Release/mypy-1.19.1]]"
RELEASE_OF:
  - "[[Product/mypy]]"
REQUIRES:
  - evidence: wheel
    source: https://pypi.org/project/mypy/1.14.1/
    spec: Python 3.8–3.13
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mypy/1.14.1/
    spec: typing-extensions 4.6–4.16 (>=4.6.0)
    target: "[[Product/typing-extensions]]"
---

mypy 1.14.1, latest patch 1.14.1, released 2023-08-10.
