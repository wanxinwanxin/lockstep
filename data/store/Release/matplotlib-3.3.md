---
type: Release
cycle: "3.3"
latest: 3.3.4
lts: false
name: matplotlib-3.3
needs:
  - cycler>=0.10
  - kiwisolver>=1.0.1
product: matplotlib
registry_source: https://pypi.org/project/matplotlib/3.3.4/
released:
  __type: date
  value: 2020-07-16
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.3.4/
    target: "[[Release/numpy-1.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.3.4/
    target: "[[Release/numpy-1.17]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.3.4/
    target: "[[Release/numpy-1.18]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.3.4/
    target: "[[Release/numpy-1.19]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.3.4/
    target: "[[Release/numpy-1.20]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.3.4/
    target: "[[Release/numpy-1.21]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.3.4/
    target: "[[Release/numpy-1.22]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.3.4/
    target: "[[Release/numpy-1.23]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.3.4/
    target: "[[Release/numpy-1.24]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.3.4/
    target: "[[Release/numpy-1.25]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.3.4/
    target: "[[Release/numpy-1.26]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.3.4/
    target: "[[Release/pillow-6.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.3.4/
    target: "[[Release/pillow-7.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.3.4/
    target: "[[Release/pillow-7.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.3.4/
    target: "[[Release/pillow-7.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.3.4/
    target: "[[Release/pillow-8.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.3.4/
    target: "[[Release/pillow-8.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.3.4/
    target: "[[Release/pillow-8.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.3.4/
    target: "[[Release/pillow-8.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.3.4/
    target: "[[Release/pillow-8.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.3.4/
    target: "[[Release/pyparsing-2.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.3.4/
    target: "[[Release/pyparsing-2.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.3.4/
    target: "[[Release/pyparsing-2.4]]"
  - evidence: wheel
    source: https://pypi.org/project/matplotlib/3.3.4/
    target: "[[Release/python-3.6]]"
  - evidence: wheel
    source: https://pypi.org/project/matplotlib/3.3.4/
    target: "[[Release/python-3.7]]"
  - evidence: wheel
    source: https://pypi.org/project/matplotlib/3.3.4/
    target: "[[Release/python-3.8]]"
  - evidence: wheel
    source: https://pypi.org/project/matplotlib/3.3.4/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.3.4/
    target: "[[Release/python-dateutil-2.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.3.4/
    target: "[[Release/python-dateutil-2.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.3.4/
    target: "[[Release/python-dateutil-2.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.3.4/
    target: "[[Release/python-dateutil-2.9]]"
NEXT:
  - "[[Release/matplotlib-3.4]]"
RELEASE_OF:
  - "[[Product/matplotlib]]"
REQUIRES:
  - evidence: issue-tracker
    source: https://github.com/matplotlib/matplotlib/issues/26778
    spec: NumPy 1.16–1.26 (built against NumPy 1; Matplotlib 3.8.4 is the first release for NumPy 2.0)
    target: "[[Product/numpy]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.3.4/
    spec: Pillow 6.2–8.4 (>=6.2.0)
    target: "[[Product/pillow]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.3.4/
    spec: pyparsing 2.2–2.4 (!=2.0.4,!=2.1.2,!=2.1.6,>=2.0.3)
    target: "[[Product/pyparsing]]"
  - evidence: wheel
    source: https://pypi.org/project/matplotlib/3.3.4/
    spec: Python 3.6–3.9
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.3.4/
    spec: python-dateutil 2.6–2.9 (>=2.1)
    target: "[[Product/python-dateutil]]"
UNDECLARED:
  - declared: Pillow >=6.2.0, written when 8.x was the newest
    source: https://pypi.org/project/matplotlib/3.3.4/
    target: "[[Release/pillow-10.0]]"
  - declared: Pillow >=6.2.0, written when 8.x was the newest
    source: https://pypi.org/project/matplotlib/3.3.4/
    target: "[[Release/pillow-10.1]]"
  - declared: Pillow >=6.2.0, written when 8.x was the newest
    source: https://pypi.org/project/matplotlib/3.3.4/
    target: "[[Release/pillow-10.2]]"
  - declared: Pillow >=6.2.0, written when 8.x was the newest
    source: https://pypi.org/project/matplotlib/3.3.4/
    target: "[[Release/pillow-10.3]]"
  - declared: Pillow >=6.2.0, written when 8.x was the newest
    source: https://pypi.org/project/matplotlib/3.3.4/
    target: "[[Release/pillow-10.4]]"
  - declared: Pillow >=6.2.0, written when 8.x was the newest
    source: https://pypi.org/project/matplotlib/3.3.4/
    target: "[[Release/pillow-11.0]]"
  - declared: Pillow >=6.2.0, written when 8.x was the newest
    source: https://pypi.org/project/matplotlib/3.3.4/
    target: "[[Release/pillow-11.1]]"
  - declared: Pillow >=6.2.0, written when 8.x was the newest
    source: https://pypi.org/project/matplotlib/3.3.4/
    target: "[[Release/pillow-11.2]]"
  - declared: Pillow >=6.2.0, written when 8.x was the newest
    source: https://pypi.org/project/matplotlib/3.3.4/
    target: "[[Release/pillow-11.3]]"
  - declared: Pillow >=6.2.0, written when 8.x was the newest
    source: https://pypi.org/project/matplotlib/3.3.4/
    target: "[[Release/pillow-12.0]]"
  - declared: Pillow >=6.2.0, written when 8.x was the newest
    source: https://pypi.org/project/matplotlib/3.3.4/
    target: "[[Release/pillow-12.1]]"
  - declared: Pillow >=6.2.0, written when 8.x was the newest
    source: https://pypi.org/project/matplotlib/3.3.4/
    target: "[[Release/pillow-12.2]]"
  - declared: Pillow >=6.2.0, written when 8.x was the newest
    source: https://pypi.org/project/matplotlib/3.3.4/
    target: "[[Release/pillow-12.3]]"
  - declared: Pillow >=6.2.0, written when 8.x was the newest
    source: https://pypi.org/project/matplotlib/3.3.4/
    target: "[[Release/pillow-13.0]]"
  - declared: Pillow >=6.2.0, written when 8.x was the newest
    source: https://pypi.org/project/matplotlib/3.3.4/
    target: "[[Release/pillow-9.0]]"
  - declared: Pillow >=6.2.0, written when 8.x was the newest
    source: https://pypi.org/project/matplotlib/3.3.4/
    target: "[[Release/pillow-9.1]]"
  - declared: Pillow >=6.2.0, written when 8.x was the newest
    source: https://pypi.org/project/matplotlib/3.3.4/
    target: "[[Release/pillow-9.2]]"
  - declared: Pillow >=6.2.0, written when 8.x was the newest
    source: https://pypi.org/project/matplotlib/3.3.4/
    target: "[[Release/pillow-9.3]]"
  - declared: Pillow >=6.2.0, written when 8.x was the newest
    source: https://pypi.org/project/matplotlib/3.3.4/
    target: "[[Release/pillow-9.4]]"
  - declared: Pillow >=6.2.0, written when 8.x was the newest
    source: https://pypi.org/project/matplotlib/3.3.4/
    target: "[[Release/pillow-9.5]]"
  - declared: pyparsing !=2.0.4,!=2.1.2,!=2.1.6,>=2.0.3, written when 2.x was the newest
    source: https://pypi.org/project/matplotlib/3.3.4/
    target: "[[Release/pyparsing-3.0]]"
  - declared: pyparsing !=2.0.4,!=2.1.2,!=2.1.6,>=2.0.3, written when 2.x was the newest
    source: https://pypi.org/project/matplotlib/3.3.4/
    target: "[[Release/pyparsing-3.1]]"
  - declared: pyparsing !=2.0.4,!=2.1.2,!=2.1.6,>=2.0.3, written when 2.x was the newest
    source: https://pypi.org/project/matplotlib/3.3.4/
    target: "[[Release/pyparsing-3.2]]"
  - declared: pyparsing !=2.0.4,!=2.1.2,!=2.1.6,>=2.0.3, written when 2.x was the newest
    source: https://pypi.org/project/matplotlib/3.3.4/
    target: "[[Release/pyparsing-3.3]]"
  - declared: python-dateutil >=2.1, written when 2.x was the newest
    source: https://pypi.org/project/matplotlib/3.3.4/
    target: "[[Release/python-dateutil-3.0]]"
  - declared: python-dateutil >=2.1, written when 2.x was the newest
    source: https://pypi.org/project/matplotlib/3.3.4/
    target: "[[Release/python-dateutil-4.0]]"
---

Matplotlib 3.3, latest patch 3.3.4, released 2020-07-16.
