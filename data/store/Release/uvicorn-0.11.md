---
type: Release
cycle: "0.11"
latest: 0.11.8
lts: false
name: uvicorn-0.11
needs:
  - httptools==0.1.*; sys_platform != "win32" and sys_platform != "cygwin" and platform_python_implementation != "PyPy"
  - uvloop>=0.14.0; sys_platform != "win32" and sys_platform != "cygwin" and platform_python_implementation != "PyPy"
product: uvicorn
registry_source: https://pypi.org/project/uvicorn/0.11.8/
released:
  __type: date
  value: 2019-12-20
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/uvicorn/0.11.8/
    target: "[[Release/click-7.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/uvicorn/0.11.8/
    target: "[[Release/click-7.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/uvicorn/0.11.8/
    target: "[[Release/h11-0.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/uvicorn/0.11.8/
    target: "[[Release/h11-0.9]]"
  - evidence: classifier
    source: https://pypi.org/project/uvicorn/0.11.8/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/uvicorn/0.11.8/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/uvicorn/0.11.8/
    target: "[[Release/python-3.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/uvicorn/0.11.8/
    target: "[[Release/websockets-8]]"
NEXT:
  - "[[Release/uvicorn-0.12]]"
RELEASE_OF:
  - "[[Product/uvicorn]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/uvicorn/0.11.8/
    spec: click 7.0–7.1 (==7.*)
    target: "[[Product/click]]"
  - evidence: requires_dist
    source: https://pypi.org/project/uvicorn/0.11.8/
    spec: h11 0.8–0.9 (<0.10,>=0.8)
    target: "[[Product/h11]]"
  - evidence: classifier
    source: https://pypi.org/project/uvicorn/0.11.8/
    spec: Python 3.6–3.8
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/uvicorn/0.11.8/
    spec: websockets 8 (==8.*)
    target: "[[Product/websockets]]"
UNDECLARED:
  - declared: Python 3.6, 3.7, 3.8
    source: https://pypi.org/project/uvicorn/0.11.8/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.6, 3.7, 3.8
    source: https://pypi.org/project/uvicorn/0.11.8/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.6, 3.7, 3.8
    source: https://pypi.org/project/uvicorn/0.11.8/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.6, 3.7, 3.8
    source: https://pypi.org/project/uvicorn/0.11.8/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.6, 3.7, 3.8
    source: https://pypi.org/project/uvicorn/0.11.8/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.6, 3.7, 3.8
    source: https://pypi.org/project/uvicorn/0.11.8/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.6, 3.7, 3.8
    source: https://pypi.org/project/uvicorn/0.11.8/
    target: "[[Release/python-3.9]]"
---

Uvicorn 0.11, latest patch 0.11.8, released 2019-12-20.
