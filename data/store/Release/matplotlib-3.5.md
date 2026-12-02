---
type: Release
cycle: "3.5"
latest: 3.5.3
lts: false
name: matplotlib-3.5
needs:
  - cycler>=0.10
  - fonttools>=4.22.0
  - kiwisolver>=1.0.1
product: matplotlib
registry_source: https://pypi.org/project/matplotlib/3.5.3/
released:
  __type: date
  value: 2021-11-16
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.5.3/
    target: "[[Release/numpy-1.17]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.5.3/
    target: "[[Release/numpy-1.18]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.5.3/
    target: "[[Release/numpy-1.19]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.5.3/
    target: "[[Release/numpy-1.20]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.5.3/
    target: "[[Release/numpy-1.21]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.5.3/
    target: "[[Release/numpy-1.22]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.5.3/
    target: "[[Release/numpy-1.23]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.5.3/
    target: "[[Release/numpy-1.24]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.5.3/
    target: "[[Release/numpy-1.25]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.5.3/
    target: "[[Release/numpy-1.26]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.5.3/
    target: "[[Release/packaging-20]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.5.3/
    target: "[[Release/packaging-21]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.5.3/
    target: "[[Release/pillow-6.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.5.3/
    target: "[[Release/pillow-7.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.5.3/
    target: "[[Release/pillow-7.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.5.3/
    target: "[[Release/pillow-7.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.5.3/
    target: "[[Release/pillow-8.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.5.3/
    target: "[[Release/pillow-8.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.5.3/
    target: "[[Release/pillow-8.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.5.3/
    target: "[[Release/pillow-8.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.5.3/
    target: "[[Release/pillow-8.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.5.3/
    target: "[[Release/pillow-9.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.5.3/
    target: "[[Release/pillow-9.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.5.3/
    target: "[[Release/pillow-9.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.5.3/
    target: "[[Release/pillow-9.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.5.3/
    target: "[[Release/pillow-9.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.5.3/
    target: "[[Release/pillow-9.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.5.3/
    target: "[[Release/pyparsing-2.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.5.3/
    target: "[[Release/pyparsing-2.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.5.3/
    target: "[[Release/pyparsing-2.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.5.3/
    target: "[[Release/pyparsing-3.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.5.3/
    target: "[[Release/pyparsing-3.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.5.3/
    target: "[[Release/pyparsing-3.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.5.3/
    target: "[[Release/pyparsing-3.3]]"
  - evidence: wheel
    source: https://pypi.org/project/matplotlib/3.5.3/
    target: "[[Release/python-3.10]]"
  - evidence: wheel
    source: https://pypi.org/project/matplotlib/3.5.3/
    target: "[[Release/python-3.7]]"
  - evidence: wheel
    source: https://pypi.org/project/matplotlib/3.5.3/
    target: "[[Release/python-3.8]]"
  - evidence: wheel
    source: https://pypi.org/project/matplotlib/3.5.3/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.5.3/
    target: "[[Release/python-dateutil-2.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.5.3/
    target: "[[Release/python-dateutil-2.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.5.3/
    target: "[[Release/python-dateutil-2.9]]"
NEXT:
  - "[[Release/matplotlib-3.6]]"
RELEASE_OF:
  - "[[Product/matplotlib]]"
REQUIRES:
  - evidence: issue-tracker
    source: https://github.com/matplotlib/matplotlib/issues/26778
    spec: NumPy 1.17–1.26 (built against NumPy 1; Matplotlib 3.8.4 is the first release for NumPy 2.0)
    target: "[[Product/numpy]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.5.3/
    spec: packaging 20–21 (>=20.0)
    target: "[[Product/packaging]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.5.3/
    spec: Pillow 6.2–9.5 (>=6.2.0)
    target: "[[Product/pillow]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.5.3/
    spec: pyparsing 2.2–3.3 (>=2.2.1)
    target: "[[Product/pyparsing]]"
  - evidence: wheel
    source: https://pypi.org/project/matplotlib/3.5.3/
    spec: Python 3.7–3.10
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.5.3/
    spec: python-dateutil 2.7–2.9 (>=2.7)
    target: "[[Product/python-dateutil]]"
UNDECLARED:
  - declared: packaging >=20.0, written when 21.x was the newest
    source: https://pypi.org/project/matplotlib/3.5.3/
    target: "[[Release/packaging-22]]"
  - declared: packaging >=20.0, written when 21.x was the newest
    source: https://pypi.org/project/matplotlib/3.5.3/
    target: "[[Release/packaging-23]]"
  - declared: packaging >=20.0, written when 21.x was the newest
    source: https://pypi.org/project/matplotlib/3.5.3/
    target: "[[Release/packaging-24.0]]"
  - declared: packaging >=20.0, written when 21.x was the newest
    source: https://pypi.org/project/matplotlib/3.5.3/
    target: "[[Release/packaging-24.2]]"
  - declared: packaging >=20.0, written when 21.x was the newest
    source: https://pypi.org/project/matplotlib/3.5.3/
    target: "[[Release/packaging-25]]"
  - declared: packaging >=20.0, written when 21.x was the newest
    source: https://pypi.org/project/matplotlib/3.5.3/
    target: "[[Release/packaging-26.2]]"
  - declared: packaging >=20.0, written when 21.x was the newest
    source: https://pypi.org/project/matplotlib/3.5.3/
    target: "[[Release/packaging-26.3]]"
  - declared: packaging >=20.0, written when 21.x was the newest
    source: https://pypi.org/project/matplotlib/3.5.3/
    target: "[[Release/packaging-26.4]]"
  - declared: Pillow >=6.2.0, written when 9.x was the newest
    source: https://pypi.org/project/matplotlib/3.5.3/
    target: "[[Release/pillow-10.0]]"
  - declared: Pillow >=6.2.0, written when 9.x was the newest
    source: https://pypi.org/project/matplotlib/3.5.3/
    target: "[[Release/pillow-10.1]]"
  - declared: Pillow >=6.2.0, written when 9.x was the newest
    source: https://pypi.org/project/matplotlib/3.5.3/
    target: "[[Release/pillow-10.2]]"
  - declared: Pillow >=6.2.0, written when 9.x was the newest
    source: https://pypi.org/project/matplotlib/3.5.3/
    target: "[[Release/pillow-10.3]]"
  - declared: Pillow >=6.2.0, written when 9.x was the newest
    source: https://pypi.org/project/matplotlib/3.5.3/
    target: "[[Release/pillow-10.4]]"
  - declared: Pillow >=6.2.0, written when 9.x was the newest
    source: https://pypi.org/project/matplotlib/3.5.3/
    target: "[[Release/pillow-11.0]]"
  - declared: Pillow >=6.2.0, written when 9.x was the newest
    source: https://pypi.org/project/matplotlib/3.5.3/
    target: "[[Release/pillow-11.1]]"
  - declared: Pillow >=6.2.0, written when 9.x was the newest
    source: https://pypi.org/project/matplotlib/3.5.3/
    target: "[[Release/pillow-11.2]]"
  - declared: Pillow >=6.2.0, written when 9.x was the newest
    source: https://pypi.org/project/matplotlib/3.5.3/
    target: "[[Release/pillow-11.3]]"
  - declared: Pillow >=6.2.0, written when 9.x was the newest
    source: https://pypi.org/project/matplotlib/3.5.3/
    target: "[[Release/pillow-12.0]]"
  - declared: Pillow >=6.2.0, written when 9.x was the newest
    source: https://pypi.org/project/matplotlib/3.5.3/
    target: "[[Release/pillow-12.1]]"
  - declared: Pillow >=6.2.0, written when 9.x was the newest
    source: https://pypi.org/project/matplotlib/3.5.3/
    target: "[[Release/pillow-12.2]]"
  - declared: Pillow >=6.2.0, written when 9.x was the newest
    source: https://pypi.org/project/matplotlib/3.5.3/
    target: "[[Release/pillow-12.3]]"
  - declared: Pillow >=6.2.0, written when 9.x was the newest
    source: https://pypi.org/project/matplotlib/3.5.3/
    target: "[[Release/pillow-13.0]]"
  - declared: python-dateutil >=2.7, written when 2.x was the newest
    source: https://pypi.org/project/matplotlib/3.5.3/
    target: "[[Release/python-dateutil-3.0]]"
  - declared: python-dateutil >=2.7, written when 2.x was the newest
    source: https://pypi.org/project/matplotlib/3.5.3/
    target: "[[Release/python-dateutil-4.0]]"
---

Matplotlib 3.5, latest patch 3.5.3, released 2021-11-16.
