---
type: Release
cycle: "2"
latest: 2.4.1
lts: false
name: mypy-2
needs:
  - ast-serialize<1.0.0,>=0.12.1
  - librt>=0.16.0; platform_python_implementation != "PyPy"
  - mypy-extensions>=1.0.0
  - tomli>=1.1.0; python_version < "3.11"
product: mypy
registry_source: https://pypi.org/project/mypy/2.4.1/
released:
  __type: date
  value: 2026-05-06
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/mypy/2.4.1/
    target: "[[Release/pathspec-1.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mypy/2.4.1/
    target: "[[Release/pathspec-1.1]]"
  - evidence: wheel
    source: https://pypi.org/project/mypy/2.4.1/
    target: "[[Release/python-3.10]]"
  - evidence: wheel
    source: https://pypi.org/project/mypy/2.4.1/
    target: "[[Release/python-3.11]]"
  - evidence: wheel
    source: https://pypi.org/project/mypy/2.4.1/
    target: "[[Release/python-3.12]]"
  - evidence: wheel
    source: https://pypi.org/project/mypy/2.4.1/
    target: "[[Release/python-3.13]]"
  - evidence: wheel
    source: https://pypi.org/project/mypy/2.4.1/
    target: "[[Release/python-3.14]]"
  - evidence: wheel
    source: https://pypi.org/project/mypy/2.4.1/
    target: "[[Release/python-3.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mypy/2.4.1/
    target: "[[Release/typing-extensions-4.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mypy/2.4.1/
    target: "[[Release/typing-extensions-4.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mypy/2.4.1/
    target: "[[Release/typing-extensions-4.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mypy/2.4.1/
    target: "[[Release/typing-extensions-4.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mypy/2.4.1/
    target: "[[Release/typing-extensions-4.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mypy/2.4.1/
    target: "[[Release/typing-extensions-4.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mypy/2.4.1/
    target: "[[Release/typing-extensions-4.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mypy/2.4.1/
    target: "[[Release/typing-extensions-4.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mypy/2.4.1/
    target: "[[Release/typing-extensions-4.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mypy/2.4.1/
    target: "[[Release/typing-extensions-4.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mypy/2.4.1/
    target: "[[Release/typing-extensions-4.9]]"
RELEASE_OF:
  - "[[Product/mypy]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/mypy/2.4.1/
    spec: pathspec 1.0–1.1 (>=1.0.0)
    target: "[[Product/pathspec]]"
  - evidence: wheel
    source: https://pypi.org/project/mypy/2.4.1/
    spec: Python 3.10–3.15
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mypy/2.4.1/
    spec: typing-extensions 4.6–4.16 (>=4.6.0 or >=4.14.0)
    target: "[[Product/typing-extensions]]"
---

mypy 2, latest patch 2.4.1, released 2026-05-06.
