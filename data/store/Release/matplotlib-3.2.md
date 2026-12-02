---
type: Release
cycle: "3.2"
latest: 3.2.2
lts: false
name: matplotlib-3.2
needs:
  - cycler>=0.10
  - kiwisolver>=1.0.1
product: matplotlib
registry_source: https://pypi.org/project/matplotlib/3.2.2/
released:
  __type: date
  value: 2020-03-04
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.2.2/
    target: "[[Release/numpy-1.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.2.2/
    target: "[[Release/numpy-1.17]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.2.2/
    target: "[[Release/numpy-1.18]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.2.2/
    target: "[[Release/numpy-1.19]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.2.2/
    target: "[[Release/numpy-1.20]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.2.2/
    target: "[[Release/numpy-1.21]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.2.2/
    target: "[[Release/numpy-1.22]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.2.2/
    target: "[[Release/numpy-1.23]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.2.2/
    target: "[[Release/numpy-1.24]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.2.2/
    target: "[[Release/numpy-1.25]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.2.2/
    target: "[[Release/numpy-1.26]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.2.2/
    target: "[[Release/pyparsing-2.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.2.2/
    target: "[[Release/pyparsing-2.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.2.2/
    target: "[[Release/pyparsing-2.4]]"
  - evidence: wheel
    source: https://pypi.org/project/matplotlib/3.2.2/
    target: "[[Release/python-3.6]]"
  - evidence: wheel
    source: https://pypi.org/project/matplotlib/3.2.2/
    target: "[[Release/python-3.7]]"
  - evidence: wheel
    source: https://pypi.org/project/matplotlib/3.2.2/
    target: "[[Release/python-3.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.2.2/
    target: "[[Release/python-dateutil-2.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.2.2/
    target: "[[Release/python-dateutil-2.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.2.2/
    target: "[[Release/python-dateutil-2.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.2.2/
    target: "[[Release/python-dateutil-2.9]]"
NEXT:
  - "[[Release/matplotlib-3.3]]"
RELEASE_OF:
  - "[[Product/matplotlib]]"
REQUIRES:
  - evidence: issue-tracker
    source: https://github.com/matplotlib/matplotlib/issues/26778
    spec: NumPy 1.16–1.26 (built against NumPy 1; Matplotlib 3.8.4 is the first release for NumPy 2.0)
    target: "[[Product/numpy]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.2.2/
    spec: pyparsing 2.2–2.4 (!=2.0.4,!=2.1.2,!=2.1.6,>=2.0.1)
    target: "[[Product/pyparsing]]"
  - evidence: wheel
    source: https://pypi.org/project/matplotlib/3.2.2/
    spec: Python 3.6–3.8
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/matplotlib/3.2.2/
    spec: python-dateutil 2.6–2.9 (>=2.1)
    target: "[[Product/python-dateutil]]"
UNDECLARED:
  - declared: pyparsing !=2.0.4,!=2.1.2,!=2.1.6,>=2.0.1, written when 2.x was the newest
    source: https://pypi.org/project/matplotlib/3.2.2/
    target: "[[Release/pyparsing-3.0]]"
  - declared: pyparsing !=2.0.4,!=2.1.2,!=2.1.6,>=2.0.1, written when 2.x was the newest
    source: https://pypi.org/project/matplotlib/3.2.2/
    target: "[[Release/pyparsing-3.1]]"
  - declared: pyparsing !=2.0.4,!=2.1.2,!=2.1.6,>=2.0.1, written when 2.x was the newest
    source: https://pypi.org/project/matplotlib/3.2.2/
    target: "[[Release/pyparsing-3.2]]"
  - declared: pyparsing !=2.0.4,!=2.1.2,!=2.1.6,>=2.0.1, written when 2.x was the newest
    source: https://pypi.org/project/matplotlib/3.2.2/
    target: "[[Release/pyparsing-3.3]]"
  - declared: python-dateutil >=2.1, written when 2.x was the newest
    source: https://pypi.org/project/matplotlib/3.2.2/
    target: "[[Release/python-dateutil-3.0]]"
  - declared: python-dateutil >=2.1, written when 2.x was the newest
    source: https://pypi.org/project/matplotlib/3.2.2/
    target: "[[Release/python-dateutil-4.0]]"
---

Matplotlib 3.2, latest patch 3.2.2, released 2020-03-04.
