---
type: Release
breaking: MarkupSafe 2.1 removed soft_unicode (use soft_str), which Jinja2 before 3.0 imports
breaking_source: https://markupsafe.palletsprojects.com/en/stable/changes/#version-2-1-0
cycle: "2.1"
latest: 2.1.5
lts: false
name: markupsafe-2.1
product: markupsafe
registry_source: https://pypi.org/project/markupsafe/2.1.5/
released:
  __type: date
  value: 2022-02-18
COMPATIBLE_WITH:
  - evidence: wheel
    source: https://pypi.org/project/markupsafe/2.1.5/
    target: "[[Release/python-3.10]]"
  - evidence: wheel
    source: https://pypi.org/project/markupsafe/2.1.5/
    target: "[[Release/python-3.11]]"
  - evidence: wheel
    source: https://pypi.org/project/markupsafe/2.1.5/
    target: "[[Release/python-3.12]]"
  - evidence: wheel
    source: https://pypi.org/project/markupsafe/2.1.5/
    target: "[[Release/python-3.7]]"
  - evidence: wheel
    source: https://pypi.org/project/markupsafe/2.1.5/
    target: "[[Release/python-3.8]]"
  - evidence: wheel
    source: https://pypi.org/project/markupsafe/2.1.5/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/markupsafe-3.0]]"
RELEASE_OF:
  - "[[Product/markupsafe]]"
REQUIRES:
  - evidence: wheel
    source: https://pypi.org/project/markupsafe/2.1.5/
    spec: Python 3.7–3.12
    target: "[[Product/python]]"
---

MarkupSafe 2.1, latest patch 2.1.5, released 2022-02-18. Breaking release: MarkupSafe 2.1 removed soft_unicode (use soft_str), which Jinja2 before 3.0 imports (https://markupsafe.palletsprojects.com/en/stable/changes/#version-2-1-0).
