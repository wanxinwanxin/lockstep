---
type: Release
cycle: "1.4"
latest: 1.4.2
lts: false
name: scikit-learn-1.4
needs:
  - joblib>=1.2.0
  - threadpoolctl>=2.0.0
product: scikit-learn
registry_source: https://pypi.org/project/scikit-learn/1.4.2/
released:
  __type: date
  value: 2024-01-18
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/1.4.2/
    target: "[[Release/numpy-1.19]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/1.4.2/
    target: "[[Release/numpy-1.20]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/1.4.2/
    target: "[[Release/numpy-1.21]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/1.4.2/
    target: "[[Release/numpy-1.22]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/1.4.2/
    target: "[[Release/numpy-1.23]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/1.4.2/
    target: "[[Release/numpy-1.24]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/1.4.2/
    target: "[[Release/numpy-1.25]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/1.4.2/
    target: "[[Release/numpy-1.26]]"
  - evidence: issue-tracker
    source: https://github.com/scikit-learn/scikit-learn/issues/27075
    target: "[[Release/numpy-2.0]]"
  - evidence: issue-tracker
    source: https://github.com/scikit-learn/scikit-learn/issues/27075
    target: "[[Release/numpy-2.1]]"
  - evidence: issue-tracker
    source: https://github.com/scikit-learn/scikit-learn/issues/27075
    target: "[[Release/numpy-2.2]]"
  - evidence: issue-tracker
    source: https://github.com/scikit-learn/scikit-learn/issues/27075
    target: "[[Release/numpy-2.3]]"
  - evidence: issue-tracker
    source: https://github.com/scikit-learn/scikit-learn/issues/27075
    target: "[[Release/numpy-2.4]]"
  - evidence: issue-tracker
    source: https://github.com/scikit-learn/scikit-learn/issues/27075
    target: "[[Release/numpy-2.5]]"
  - evidence: wheel
    source: https://pypi.org/project/scikit-learn/1.4.2/
    target: "[[Release/python-3.10]]"
  - evidence: wheel
    source: https://pypi.org/project/scikit-learn/1.4.2/
    target: "[[Release/python-3.11]]"
  - evidence: wheel
    source: https://pypi.org/project/scikit-learn/1.4.2/
    target: "[[Release/python-3.12]]"
  - evidence: wheel
    source: https://pypi.org/project/scikit-learn/1.4.2/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/1.4.2/
    target: "[[Release/scipy-1.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/1.4.2/
    target: "[[Release/scipy-1.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/1.4.2/
    target: "[[Release/scipy-1.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/1.4.2/
    target: "[[Release/scipy-1.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/1.4.2/
    target: "[[Release/scipy-1.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/1.4.2/
    target: "[[Release/scipy-1.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/1.4.2/
    target: "[[Release/scipy-1.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/1.4.2/
    target: "[[Release/scipy-1.17]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/1.4.2/
    target: "[[Release/scipy-1.18]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/1.4.2/
    target: "[[Release/scipy-1.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/1.4.2/
    target: "[[Release/scipy-1.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/1.4.2/
    target: "[[Release/scipy-1.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/1.4.2/
    target: "[[Release/scipy-1.9]]"
NEXT:
  - "[[Release/scikit-learn-1.5]]"
RELEASE_OF:
  - "[[Product/scikit-learn]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/1.4.2/
    spec: NumPy 1.19–1.26 (>=1.19.5)
    target: "[[Product/numpy]]"
  - evidence: wheel
    source: https://pypi.org/project/scikit-learn/1.4.2/
    spec: Python 3.9–3.12
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/1.4.2/
    spec: SciPy 1.6–1.18 (>=1.6.0)
    target: "[[Product/scipy]]"
---

scikit-learn 1.4, latest patch 1.4.2, released 2024-01-18.
