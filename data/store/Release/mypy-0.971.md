---
type: Release
cycle: "0.971"
latest: "0.971"
lts: false
name: mypy-0.971
needs:
  - mypy-extensions>=0.4.3
  - tomli>=1.1.0; python_version < "3.11"
  - typed-ast<2,>=1.4.0; python_version < "3.8"
product: mypy
registry_source: https://pypi.org/project/mypy/0.971/
released:
  __type: date
  value: 2021-12-15
COMPATIBLE_WITH:
  - evidence: wheel
    source: https://pypi.org/project/mypy/0.971/
    target: "[[Release/python-3.10]]"
  - evidence: wheel
    source: https://pypi.org/project/mypy/0.971/
    target: "[[Release/python-3.6]]"
  - evidence: wheel
    source: https://pypi.org/project/mypy/0.971/
    target: "[[Release/python-3.7]]"
  - evidence: wheel
    source: https://pypi.org/project/mypy/0.971/
    target: "[[Release/python-3.8]]"
  - evidence: wheel
    source: https://pypi.org/project/mypy/0.971/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mypy/0.971/
    target: "[[Release/typing-extensions-3.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mypy/0.971/
    target: "[[Release/typing-extensions-4.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mypy/0.971/
    target: "[[Release/typing-extensions-4.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mypy/0.971/
    target: "[[Release/typing-extensions-4.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mypy/0.971/
    target: "[[Release/typing-extensions-4.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mypy/0.971/
    target: "[[Release/typing-extensions-4.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mypy/0.971/
    target: "[[Release/typing-extensions-4.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mypy/0.971/
    target: "[[Release/typing-extensions-4.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mypy/0.971/
    target: "[[Release/typing-extensions-4.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mypy/0.971/
    target: "[[Release/typing-extensions-4.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mypy/0.971/
    target: "[[Release/typing-extensions-4.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mypy/0.971/
    target: "[[Release/typing-extensions-4.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mypy/0.971/
    target: "[[Release/typing-extensions-4.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mypy/0.971/
    target: "[[Release/typing-extensions-4.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mypy/0.971/
    target: "[[Release/typing-extensions-4.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mypy/0.971/
    target: "[[Release/typing-extensions-4.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mypy/0.971/
    target: "[[Release/typing-extensions-4.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mypy/0.971/
    target: "[[Release/typing-extensions-4.9]]"
NEXT:
  - "[[Release/mypy-0.991]]"
RELEASE_OF:
  - "[[Product/mypy]]"
REQUIRES:
  - evidence: wheel
    source: https://pypi.org/project/mypy/0.971/
    spec: Python 3.6–3.10
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mypy/0.971/
    spec: typing-extensions 3.10–4.16 (>=3.10)
    target: "[[Product/typing-extensions]]"
---

mypy 0.971, latest patch 0.971, released 2021-12-15.
