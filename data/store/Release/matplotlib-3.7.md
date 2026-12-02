---
type: Release
cycle: "3.7"
latest: 3.7.5
lts: false
name: matplotlib-3.7
needs:
  - contourpy>=1.0.1
  - cycler>=0.10
  - fonttools>=4.22.0
  - importlib-resources>=3.2.0; python_version < "3.10"
  - kiwisolver>=1.0.1
product: matplotlib
registry_source: https://pypi.org/project/matplotlib/3.7.5/
released:
  __type: date
  value: 2023-02-13
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.7.5/
    target: "[[Release/numpy-1.20]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.7.5/
    target: "[[Release/numpy-1.21]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.7.5/
    target: "[[Release/numpy-1.22]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.7.5/
    target: "[[Release/numpy-1.23]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.7.5/
    target: "[[Release/numpy-1.24]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.7.5/
    target: "[[Release/numpy-1.25]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.7.5/
    target: "[[Release/numpy-1.26]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.7.5/
    target: "[[Release/packaging-20]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.7.5/
    target: "[[Release/packaging-21]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.7.5/
    target: "[[Release/packaging-22]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.7.5/
    target: "[[Release/packaging-23]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.7.5/
    target: "[[Release/pillow-10.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.7.5/
    target: "[[Release/pillow-10.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.7.5/
    target: "[[Release/pillow-10.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.7.5/
    target: "[[Release/pillow-10.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.7.5/
    target: "[[Release/pillow-10.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.7.5/
    target: "[[Release/pillow-6.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.7.5/
    target: "[[Release/pillow-7.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.7.5/
    target: "[[Release/pillow-7.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.7.5/
    target: "[[Release/pillow-7.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.7.5/
    target: "[[Release/pillow-8.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.7.5/
    target: "[[Release/pillow-8.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.7.5/
    target: "[[Release/pillow-8.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.7.5/
    target: "[[Release/pillow-8.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.7.5/
    target: "[[Release/pillow-8.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.7.5/
    target: "[[Release/pillow-9.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.7.5/
    target: "[[Release/pillow-9.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.7.5/
    target: "[[Release/pillow-9.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.7.5/
    target: "[[Release/pillow-9.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.7.5/
    target: "[[Release/pillow-9.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.7.5/
    target: "[[Release/pillow-9.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.7.5/
    target: "[[Release/pyparsing-2.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.7.5/
    target: "[[Release/pyparsing-2.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.7.5/
    target: "[[Release/pyparsing-3.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.7.5/
    target: "[[Release/pyparsing-3.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.7.5/
    target: "[[Release/pyparsing-3.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.7.5/
    target: "[[Release/pyparsing-3.3]]"
  - evidence: wheel
    source: https://pypi.org/project/matplotlib/3.7.5/
    target: "[[Release/python-3.10]]"
  - evidence: wheel
    source: https://pypi.org/project/matplotlib/3.7.5/
    target: "[[Release/python-3.11]]"
  - evidence: wheel
    source: https://pypi.org/project/matplotlib/3.7.5/
    target: "[[Release/python-3.12]]"
  - evidence: wheel
    source: https://pypi.org/project/matplotlib/3.7.5/
    target: "[[Release/python-3.8]]"
  - evidence: wheel
    source: https://pypi.org/project/matplotlib/3.7.5/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.7.5/
    target: "[[Release/python-dateutil-2.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.7.5/
    target: "[[Release/python-dateutil-2.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.7.5/
    target: "[[Release/python-dateutil-2.9]]"
NEXT:
  - "[[Release/matplotlib-3.8]]"
RELEASE_OF:
  - "[[Product/matplotlib]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.7.5/
    spec: NumPy 1.20–1.26 (<2,>=1.20)
    target: "[[Product/numpy]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.7.5/
    spec: packaging 20–23 (>=20.0)
    target: "[[Product/packaging]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.7.5/
    spec: Pillow 6.2–10.4 (>=6.2.0)
    target: "[[Product/pillow]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.7.5/
    spec: pyparsing 2.3–3.3 (>=2.3.1)
    target: "[[Product/pyparsing]]"
  - evidence: wheel
    source: https://pypi.org/project/matplotlib/3.7.5/
    spec: Python 3.8–3.12
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.7.5/
    spec: python-dateutil 2.7–2.9 (>=2.7)
    target: "[[Product/python-dateutil]]"
UNDECLARED:
  - declared: packaging >=20.0, written when 23.x was the newest
    source: https://pypi.org/project/matplotlib/3.7.5/
    target: "[[Release/packaging-24.0]]"
  - declared: packaging >=20.0, written when 23.x was the newest
    source: https://pypi.org/project/matplotlib/3.7.5/
    target: "[[Release/packaging-24.2]]"
  - declared: packaging >=20.0, written when 23.x was the newest
    source: https://pypi.org/project/matplotlib/3.7.5/
    target: "[[Release/packaging-25]]"
  - declared: packaging >=20.0, written when 23.x was the newest
    source: https://pypi.org/project/matplotlib/3.7.5/
    target: "[[Release/packaging-26.2]]"
  - declared: packaging >=20.0, written when 23.x was the newest
    source: https://pypi.org/project/matplotlib/3.7.5/
    target: "[[Release/packaging-26.3]]"
  - declared: packaging >=20.0, written when 23.x was the newest
    source: https://pypi.org/project/matplotlib/3.7.5/
    target: "[[Release/packaging-26.4]]"
  - declared: Pillow >=6.2.0, written when 10.x was the newest
    source: https://pypi.org/project/matplotlib/3.7.5/
    target: "[[Release/pillow-11.0]]"
  - declared: Pillow >=6.2.0, written when 10.x was the newest
    source: https://pypi.org/project/matplotlib/3.7.5/
    target: "[[Release/pillow-11.1]]"
  - declared: Pillow >=6.2.0, written when 10.x was the newest
    source: https://pypi.org/project/matplotlib/3.7.5/
    target: "[[Release/pillow-11.2]]"
  - declared: Pillow >=6.2.0, written when 10.x was the newest
    source: https://pypi.org/project/matplotlib/3.7.5/
    target: "[[Release/pillow-11.3]]"
  - declared: Pillow >=6.2.0, written when 10.x was the newest
    source: https://pypi.org/project/matplotlib/3.7.5/
    target: "[[Release/pillow-12.0]]"
  - declared: Pillow >=6.2.0, written when 10.x was the newest
    source: https://pypi.org/project/matplotlib/3.7.5/
    target: "[[Release/pillow-12.1]]"
  - declared: Pillow >=6.2.0, written when 10.x was the newest
    source: https://pypi.org/project/matplotlib/3.7.5/
    target: "[[Release/pillow-12.2]]"
  - declared: Pillow >=6.2.0, written when 10.x was the newest
    source: https://pypi.org/project/matplotlib/3.7.5/
    target: "[[Release/pillow-12.3]]"
  - declared: Pillow >=6.2.0, written when 10.x was the newest
    source: https://pypi.org/project/matplotlib/3.7.5/
    target: "[[Release/pillow-13.0]]"
  - declared: python-dateutil >=2.7, written when 2.x was the newest
    source: https://pypi.org/project/matplotlib/3.7.5/
    target: "[[Release/python-dateutil-3.0]]"
  - declared: python-dateutil >=2.7, written when 2.x was the newest
    source: https://pypi.org/project/matplotlib/3.7.5/
    target: "[[Release/python-dateutil-4.0]]"
---

Matplotlib 3.7, latest patch 3.7.5, released 2023-02-13.
