---
type: Release
cycle: "0.991"
latest: "0.991"
lts: false
name: mypy-0.991
needs:
  - mypy-extensions>=0.4.3
  - tomli>=1.1.0; python_version < "3.11"
  - typed-ast<2,>=1.4.0; python_version < "3.8"
product: mypy
registry_source: https://pypi.org/project/mypy/0.991/
released:
  __type: date
  value: 2022-09-26
COMPATIBLE_WITH:
  - evidence: wheel
    source: https://pypi.org/project/mypy/0.991/
    target: "[[Release/python-3.10]]"
  - evidence: wheel
    source: https://pypi.org/project/mypy/0.991/
    target: "[[Release/python-3.11]]"
  - evidence: wheel
    source: https://pypi.org/project/mypy/0.991/
    target: "[[Release/python-3.7]]"
  - evidence: wheel
    source: https://pypi.org/project/mypy/0.991/
    target: "[[Release/python-3.8]]"
  - evidence: wheel
    source: https://pypi.org/project/mypy/0.991/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mypy/0.991/
    target: "[[Release/typing-extensions-3.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mypy/0.991/
    target: "[[Release/typing-extensions-4.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mypy/0.991/
    target: "[[Release/typing-extensions-4.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mypy/0.991/
    target: "[[Release/typing-extensions-4.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mypy/0.991/
    target: "[[Release/typing-extensions-4.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mypy/0.991/
    target: "[[Release/typing-extensions-4.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mypy/0.991/
    target: "[[Release/typing-extensions-4.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mypy/0.991/
    target: "[[Release/typing-extensions-4.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mypy/0.991/
    target: "[[Release/typing-extensions-4.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mypy/0.991/
    target: "[[Release/typing-extensions-4.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mypy/0.991/
    target: "[[Release/typing-extensions-4.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mypy/0.991/
    target: "[[Release/typing-extensions-4.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mypy/0.991/
    target: "[[Release/typing-extensions-4.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mypy/0.991/
    target: "[[Release/typing-extensions-4.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mypy/0.991/
    target: "[[Release/typing-extensions-4.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mypy/0.991/
    target: "[[Release/typing-extensions-4.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mypy/0.991/
    target: "[[Release/typing-extensions-4.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mypy/0.991/
    target: "[[Release/typing-extensions-4.9]]"
NEXT:
  - "[[Release/mypy-1.4.1]]"
RELEASE_OF:
  - "[[Product/mypy]]"
REQUIRES:
  - evidence: wheel
    source: https://pypi.org/project/mypy/0.991/
    spec: Python 3.7–3.11
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mypy/0.991/
    spec: typing-extensions 3.10–4.16 (>=3.10)
    target: "[[Product/typing-extensions]]"
---

mypy 0.991, latest patch 0.991, released 2022-09-26.
