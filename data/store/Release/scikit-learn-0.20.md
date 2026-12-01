---
type: Release
cycle: "0.20"
latest: 0.20.4
lts: false
name: scikit-learn-0.20
product: scikit-learn
registry_source: https://pypi.org/project/scikit-learn/0.20.4/
released:
  __type: date
  value: 2018-09-26
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/0.20.4/
    target: "[[Release/numpy-1.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/0.20.4/
    target: "[[Release/numpy-1.17]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/0.20.4/
    target: "[[Release/numpy-1.18]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/0.20.4/
    target: "[[Release/numpy-1.19]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/0.20.4/
    target: "[[Release/numpy-1.20]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/0.20.4/
    target: "[[Release/numpy-1.21]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/0.20.4/
    target: "[[Release/numpy-1.22]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/0.20.4/
    target: "[[Release/numpy-1.23]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/0.20.4/
    target: "[[Release/numpy-1.24]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/0.20.4/
    target: "[[Release/numpy-1.25]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/0.20.4/
    target: "[[Release/numpy-1.26]]"
  - evidence: wheel
    source: https://pypi.org/project/scikit-learn/0.20.4/
    target: "[[Release/python-3.6]]"
  - evidence: wheel
    source: https://pypi.org/project/scikit-learn/0.20.4/
    target: "[[Release/python-3.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/0.20.4/
    target: "[[Release/scipy-1.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/0.20.4/
    target: "[[Release/scipy-1.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/0.20.4/
    target: "[[Release/scipy-1.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/0.20.4/
    target: "[[Release/scipy-1.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/0.20.4/
    target: "[[Release/scipy-1.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/0.20.4/
    target: "[[Release/scipy-1.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/0.20.4/
    target: "[[Release/scipy-1.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/0.20.4/
    target: "[[Release/scipy-1.17]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/0.20.4/
    target: "[[Release/scipy-1.18]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/0.20.4/
    target: "[[Release/scipy-1.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/0.20.4/
    target: "[[Release/scipy-1.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/0.20.4/
    target: "[[Release/scipy-1.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/0.20.4/
    target: "[[Release/scipy-1.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/0.20.4/
    target: "[[Release/scipy-1.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/0.20.4/
    target: "[[Release/scipy-1.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/0.20.4/
    target: "[[Release/scipy-1.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/0.20.4/
    target: "[[Release/scipy-1.9]]"
NEXT:
  - "[[Release/scikit-learn-0.21]]"
RELEASE_OF:
  - "[[Product/scikit-learn]]"
REQUIRES:
  - evidence: issue-tracker
    source: https://github.com/scikit-learn/scikit-learn/issues/27075
    spec: NumPy 1.16–1.26 (built against NumPy 1; scikit-learn 1.4.2 is the first release for NumPy 2.0)
    target: "[[Product/numpy]]"
  - evidence: wheel
    source: https://pypi.org/project/scikit-learn/0.20.4/
    spec: Python 3.6–3.7
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/0.20.4/
    spec: SciPy 1.2–1.18 (>=0.13.3)
    target: "[[Product/scipy]]"
---

scikit-learn 0.20, latest patch 0.20.4, released 2018-09-26.
