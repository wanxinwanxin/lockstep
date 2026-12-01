---
type: Release
breaking: Pillow 10 removed deprecated constants and methods, such as Image.ANTIALIAS
breaking_source: https://pillow.readthedocs.io/en/stable/releasenotes/10.0.0.html
cycle: "10.0"
latest: 10.0.1
lts: false
name: pillow-10.0
product: pillow
registry_source: https://pypi.org/project/pillow/10.0.1/
released:
  __type: date
  value: 2023-07-01
COMPATIBLE_WITH:
  - evidence: wheel
    source: https://pypi.org/project/pillow/10.0.1/
    target: "[[Release/python-3.10]]"
  - evidence: wheel
    source: https://pypi.org/project/pillow/10.0.1/
    target: "[[Release/python-3.11]]"
  - evidence: wheel
    source: https://pypi.org/project/pillow/10.0.1/
    target: "[[Release/python-3.12]]"
  - evidence: wheel
    source: https://pypi.org/project/pillow/10.0.1/
    target: "[[Release/python-3.8]]"
  - evidence: wheel
    source: https://pypi.org/project/pillow/10.0.1/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/pillow-10.1]]"
RELEASE_OF:
  - "[[Product/pillow]]"
REQUIRES:
  - evidence: wheel
    source: https://pypi.org/project/pillow/10.0.1/
    spec: Python 3.8–3.12
    target: "[[Product/python]]"
---

Pillow 10.0, latest patch 10.0.1, released 2023-07-01. Breaking release: Pillow 10 removed deprecated constants and methods, such as Image.ANTIALIAS (https://pillow.readthedocs.io/en/stable/releasenotes/10.0.0.html).
