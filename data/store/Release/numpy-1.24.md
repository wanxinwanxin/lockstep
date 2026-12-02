---
type: Release
breaking: NumPy 1.24 expired the deprecated aliases np.float, np.int, np.bool, np.object, np.str and np.complex, so code that uses them fails
breaking_source: https://numpy.org/doc/stable/release/1.24.0-notes.html#expired-deprecations
cycle: "1.24"
eol:
  __type: date
  value: 2024-12-19
eol_source: https://endoflife.date/numpy
latest: 1.24.4
lts: false
name: numpy-1.24
product: numpy
registry_source: https://pypi.org/project/numpy/1.24.4/
released:
  __type: date
  value: 2022-12-18
COMPATIBLE_WITH:
  - evidence: wheel
    source: https://pypi.org/project/numpy/1.24.4/
    target: "[[Release/python-3.10]]"
  - evidence: wheel
    source: https://pypi.org/project/numpy/1.24.4/
    target: "[[Release/python-3.11]]"
  - evidence: wheel
    source: https://pypi.org/project/numpy/1.24.4/
    target: "[[Release/python-3.8]]"
  - evidence: wheel
    source: https://pypi.org/project/numpy/1.24.4/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/numpy-1.25]]"
RELEASE_OF:
  - "[[Product/numpy]]"
REQUIRES:
  - evidence: wheel
    source: https://pypi.org/project/numpy/1.24.4/
    spec: Python 3.8–3.11
    target: "[[Product/python]]"
---

NumPy 1.24, latest patch 1.24.4, released 2022-12-18, end of life 2024-12-19. Breaking release: NumPy 1.24 expired the deprecated aliases np.float, np.int, np.bool, np.object, np.str and np.complex, so code that uses them fails (https://numpy.org/doc/stable/release/1.24.0-notes.html#expired-deprecations).
