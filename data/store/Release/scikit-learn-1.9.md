---
type: Release
cycle: "1.9"
latest: 1.9.1
lts: false
name: scikit-learn-1.9
needs:
  - joblib>=1.4.0
  - narwhals>=2.0.1
  - threadpoolctl>=3.5.0
product: scikit-learn
registry_source: https://pypi.org/project/scikit-learn/1.9.1/
released:
  __type: date
  value: 2026-06-02
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/1.9.1/
    target: "[[Release/numpy-1.24]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/1.9.1/
    target: "[[Release/numpy-1.25]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/1.9.1/
    target: "[[Release/numpy-1.26]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/1.9.1/
    target: "[[Release/numpy-2.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/1.9.1/
    target: "[[Release/numpy-2.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/1.9.1/
    target: "[[Release/numpy-2.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/1.9.1/
    target: "[[Release/numpy-2.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/1.9.1/
    target: "[[Release/numpy-2.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/1.9.1/
    target: "[[Release/numpy-2.5]]"
  - evidence: wheel
    source: https://pypi.org/project/scikit-learn/1.9.1/
    target: "[[Release/python-3.11]]"
  - evidence: wheel
    source: https://pypi.org/project/scikit-learn/1.9.1/
    target: "[[Release/python-3.12]]"
  - evidence: wheel
    source: https://pypi.org/project/scikit-learn/1.9.1/
    target: "[[Release/python-3.13]]"
  - evidence: wheel
    source: https://pypi.org/project/scikit-learn/1.9.1/
    target: "[[Release/python-3.14]]"
  - evidence: wheel
    source: https://pypi.org/project/scikit-learn/1.9.1/
    target: "[[Release/python-3.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/1.9.1/
    target: "[[Release/scipy-1.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/1.9.1/
    target: "[[Release/scipy-1.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/1.9.1/
    target: "[[Release/scipy-1.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/1.9.1/
    target: "[[Release/scipy-1.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/1.9.1/
    target: "[[Release/scipy-1.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/1.9.1/
    target: "[[Release/scipy-1.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/1.9.1/
    target: "[[Release/scipy-1.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/1.9.1/
    target: "[[Release/scipy-1.17]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/1.9.1/
    target: "[[Release/scipy-1.18]]"
RELEASE_OF:
  - "[[Product/scikit-learn]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/1.9.1/
    spec: NumPy 1.24–2.5 (>=1.24.1)
    target: "[[Product/numpy]]"
  - evidence: wheel
    source: https://pypi.org/project/scikit-learn/1.9.1/
    spec: Python 3.11–3.15
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/scikit-learn/1.9.1/
    spec: SciPy 1.10–1.18 (>=1.10.0)
    target: "[[Product/scipy]]"
---

scikit-learn 1.9, latest patch 1.9.1, released 2026-06-02.
