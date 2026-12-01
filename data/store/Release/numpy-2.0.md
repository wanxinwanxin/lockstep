---
type: Release
breaking: NumPy 2.0 removed long-deprecated names (np.float_, np.NaN, np.Inf, ...) and changed its C ABI
breaking_source: https://numpy.org/doc/stable/numpy_2_0_migration_guide.html
cycle: "2.0"
eol:
  __type: date
  value: 2026-06-17
eol_source: https://endoflife.date/numpy
latest: 2.0.2
lts: false
name: numpy-2.0
product: numpy
registry_source: https://pypi.org/project/numpy/2.0.2/
released:
  __type: date
  value: 2024-06-16
COMPATIBLE_WITH:
  - evidence: wheel
    source: https://pypi.org/project/numpy/2.0.2/
    target: "[[Release/python-3.10]]"
  - evidence: wheel
    source: https://pypi.org/project/numpy/2.0.2/
    target: "[[Release/python-3.11]]"
  - evidence: wheel
    source: https://pypi.org/project/numpy/2.0.2/
    target: "[[Release/python-3.12]]"
  - evidence: wheel
    source: https://pypi.org/project/numpy/2.0.2/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/numpy-2.1]]"
RELEASE_OF:
  - "[[Product/numpy]]"
REQUIRES:
  - evidence: wheel
    source: https://pypi.org/project/numpy/2.0.2/
    spec: Python 3.9–3.12
    target: "[[Product/python]]"
---

NumPy 2.0, latest patch 2.0.2, released 2024-06-16, end of life 2026-06-17. Breaking release: NumPy 2.0 removed long-deprecated names (np.float_, np.NaN, np.Inf, ...) and changed its C ABI (https://numpy.org/doc/stable/numpy_2_0_migration_guide.html).
