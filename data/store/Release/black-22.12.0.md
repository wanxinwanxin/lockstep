---
type: Release
cycle: 22.12.0
latest: 22.12.0
lts: false
name: black-22.12.0
needs:
  - mypy-extensions>=0.4.3
  - tomli>=1.1.0; python_full_version < "3.11.0a7"
  - typed-ast>=1.4.2; python_version < "3.8" and implementation_name == "cpython"
product: black
registry_source: https://pypi.org/project/black/22.12.0/
released:
  __type: date
  value: 2022-10-06
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/black/22.12.0/
    target: "[[Release/click-8.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/black/22.12.0/
    target: "[[Release/click-8.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/black/22.12.0/
    target: "[[Release/click-8.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/black/22.12.0/
    target: "[[Release/click-8.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/black/22.12.0/
    target: "[[Release/click-8.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/black/22.12.0/
    target: "[[Release/click-8.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/black/22.12.0/
    target: "[[Release/pathspec-0.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/black/22.12.0/
    target: "[[Release/pathspec-0.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/black/22.12.0/
    target: "[[Release/pathspec-0.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/black/22.12.0/
    target: "[[Release/pathspec-0.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/black/22.12.0/
    target: "[[Release/platformdirs-2.0.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/black/22.12.0/
    target: "[[Release/platformdirs-2.4.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/black/22.12.0/
    target: "[[Release/platformdirs-2.6.2]]"
  - evidence: wheel
    source: https://pypi.org/project/black/22.12.0/
    target: "[[Release/python-3.10]]"
  - evidence: wheel
    source: https://pypi.org/project/black/22.12.0/
    target: "[[Release/python-3.11]]"
  - evidence: wheel
    source: https://pypi.org/project/black/22.12.0/
    target: "[[Release/python-3.7]]"
  - evidence: wheel
    source: https://pypi.org/project/black/22.12.0/
    target: "[[Release/python-3.8]]"
  - evidence: wheel
    source: https://pypi.org/project/black/22.12.0/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/black/22.12.0/
    target: "[[Release/typing-extensions-3.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/black/22.12.0/
    target: "[[Release/typing-extensions-4.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/black/22.12.0/
    target: "[[Release/typing-extensions-4.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/black/22.12.0/
    target: "[[Release/typing-extensions-4.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/black/22.12.0/
    target: "[[Release/typing-extensions-4.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/black/22.12.0/
    target: "[[Release/typing-extensions-4.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/black/22.12.0/
    target: "[[Release/typing-extensions-4.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/black/22.12.0/
    target: "[[Release/typing-extensions-4.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/black/22.12.0/
    target: "[[Release/typing-extensions-4.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/black/22.12.0/
    target: "[[Release/typing-extensions-4.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/black/22.12.0/
    target: "[[Release/typing-extensions-4.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/black/22.12.0/
    target: "[[Release/typing-extensions-4.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/black/22.12.0/
    target: "[[Release/typing-extensions-4.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/black/22.12.0/
    target: "[[Release/typing-extensions-4.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/black/22.12.0/
    target: "[[Release/typing-extensions-4.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/black/22.12.0/
    target: "[[Release/typing-extensions-4.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/black/22.12.0/
    target: "[[Release/typing-extensions-4.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/black/22.12.0/
    target: "[[Release/typing-extensions-4.9]]"
NEXT:
  - "[[Release/black-23.3.0]]"
RELEASE_OF:
  - "[[Product/black]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/black/22.12.0/
    spec: click 8.0–8.5 (>=8.0.0)
    target: "[[Product/click]]"
  - evidence: requires_dist
    source: https://pypi.org/project/black/22.12.0/
    spec: pathspec 0.9–0.12 (>=0.9.0)
    target: "[[Product/pathspec]]"
  - evidence: requires_dist
    source: https://pypi.org/project/black/22.12.0/
    spec: platformdirs 2.0.2–2.6.2 (>=2)
    target: "[[Product/platformdirs]]"
  - evidence: wheel
    source: https://pypi.org/project/black/22.12.0/
    spec: Python 3.7–3.11
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/black/22.12.0/
    spec: typing-extensions 3.10–4.16 (>=3.10.0.0)
    target: "[[Product/typing-extensions]]"
UNDECLARED:
  - declared: pathspec >=0.9.0, written when 0.x was the newest
    source: https://pypi.org/project/black/22.12.0/
    target: "[[Release/pathspec-1.0]]"
  - declared: pathspec >=0.9.0, written when 0.x was the newest
    source: https://pypi.org/project/black/22.12.0/
    target: "[[Release/pathspec-1.1]]"
  - declared: platformdirs >=2, written when 2.x was the newest
    source: https://pypi.org/project/black/22.12.0/
    target: "[[Release/platformdirs-3]]"
  - declared: platformdirs >=2, written when 2.x was the newest
    source: https://pypi.org/project/black/22.12.0/
    target: "[[Release/platformdirs-4.0.0]]"
  - declared: platformdirs >=2, written when 2.x was the newest
    source: https://pypi.org/project/black/22.12.0/
    target: "[[Release/platformdirs-4.12.4]]"
  - declared: platformdirs >=2, written when 2.x was the newest
    source: https://pypi.org/project/black/22.12.0/
    target: "[[Release/platformdirs-4.14.9]]"
  - declared: platformdirs >=2, written when 2.x was the newest
    source: https://pypi.org/project/black/22.12.0/
    target: "[[Release/platformdirs-4.3.6]]"
  - declared: platformdirs >=2, written when 2.x was the newest
    source: https://pypi.org/project/black/22.12.0/
    target: "[[Release/platformdirs-4.4.0]]"
---

black 22.12.0, latest patch 22.12.0, released 2022-10-06.
