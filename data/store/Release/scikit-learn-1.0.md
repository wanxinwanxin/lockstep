---
type: Release
cycle: "1.0"
latest: 1.0.2
lts: false
name: scikit-learn-1.0
needs:
  - joblib>=0.11
  - threadpoolctl>=2.0.0
product: scikit-learn
registry_source: https://pypi.org/project/scikit-learn/1.0.2/
released:
  __type: date
  value: 2021-09-24
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/1.0.2/
    target: "[[Release/numpy-1.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/1.0.2/
    target: "[[Release/numpy-1.17]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/1.0.2/
    target: "[[Release/numpy-1.18]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/1.0.2/
    target: "[[Release/numpy-1.19]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/1.0.2/
    target: "[[Release/numpy-1.20]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/1.0.2/
    target: "[[Release/numpy-1.21]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/1.0.2/
    target: "[[Release/numpy-1.22]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/1.0.2/
    target: "[[Release/numpy-1.23]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/1.0.2/
    target: "[[Release/numpy-1.24]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/1.0.2/
    target: "[[Release/numpy-1.25]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/1.0.2/
    target: "[[Release/numpy-1.26]]"
  - evidence: wheel
    source: https://pypi.org/project/scikit-learn/1.0.2/
    target: "[[Release/python-3.10]]"
  - evidence: wheel
    source: https://pypi.org/project/scikit-learn/1.0.2/
    target: "[[Release/python-3.7]]"
  - evidence: wheel
    source: https://pypi.org/project/scikit-learn/1.0.2/
    target: "[[Release/python-3.8]]"
  - evidence: wheel
    source: https://pypi.org/project/scikit-learn/1.0.2/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/1.0.2/
    target: "[[Release/scipy-1.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/1.0.2/
    target: "[[Release/scipy-1.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/1.0.2/
    target: "[[Release/scipy-1.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/1.0.2/
    target: "[[Release/scipy-1.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/1.0.2/
    target: "[[Release/scipy-1.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/1.0.2/
    target: "[[Release/scipy-1.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/1.0.2/
    target: "[[Release/scipy-1.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/1.0.2/
    target: "[[Release/scipy-1.17]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/1.0.2/
    target: "[[Release/scipy-1.18]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/1.0.2/
    target: "[[Release/scipy-1.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/1.0.2/
    target: "[[Release/scipy-1.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/1.0.2/
    target: "[[Release/scipy-1.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/1.0.2/
    target: "[[Release/scipy-1.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/1.0.2/
    target: "[[Release/scipy-1.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/1.0.2/
    target: "[[Release/scipy-1.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/1.0.2/
    target: "[[Release/scipy-1.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/1.0.2/
    target: "[[Release/scipy-1.9]]"
NEXT:
  - "[[Release/scikit-learn-1.1]]"
RELEASE_OF:
  - "[[Product/scikit-learn]]"
REQUIRES:
  - evidence: issue-tracker
    source: https://github.com/scikit-learn/scikit-learn/issues/27075
    spec: NumPy 1.16–1.26 (built against NumPy 1; scikit-learn 1.4.2 is the first release for NumPy 2.0)
    target: "[[Product/numpy]]"
  - evidence: wheel
    source: https://pypi.org/project/scikit-learn/1.0.2/
    spec: Python 3.7–3.10
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/1.0.2/
    spec: SciPy 1.2–1.18 (>=1.1.0)
    target: "[[Product/scipy]]"
---

scikit-learn 1.0, latest patch 1.0.2, released 2021-09-24.
