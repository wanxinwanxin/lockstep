---
type: Release
cycle: "0.133"
latest: 0.133.1
lts: false
name: fastapi-0.133
needs:
  - annotated-doc>=0.0.2
  - typing-inspection>=0.4.2
product: fastapi
registry_source: https://pypi.org/project/fastapi/0.133.1/
released:
  __type: date
  value: 2026-02-24
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/fastapi/0.133.1/
    target: "[[Release/pydantic-2.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/fastapi/0.133.1/
    target: "[[Release/pydantic-2.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/fastapi/0.133.1/
    target: "[[Release/pydantic-2.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/fastapi/0.133.1/
    target: "[[Release/pydantic-2.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/fastapi/0.133.1/
    target: "[[Release/pydantic-2.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/fastapi/0.133.1/
    target: "[[Release/pydantic-2.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/fastapi/0.133.1/
    target: "[[Release/pydantic-2.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/fastapi/0.133.1/
    target: "[[Release/pydantic-2.9]]"
  - evidence: classifier
    source: https://pypi.org/project/fastapi/0.133.1/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/fastapi/0.133.1/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/fastapi/0.133.1/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/fastapi/0.133.1/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/fastapi/0.133.1/
    target: "[[Release/python-3.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/fastapi/0.133.1/
    target: "[[Release/starlette-0.40]]"
  - evidence: requires_dist
    source: https://pypi.org/project/fastapi/0.133.1/
    target: "[[Release/starlette-0.41]]"
  - evidence: requires_dist
    source: https://pypi.org/project/fastapi/0.133.1/
    target: "[[Release/starlette-0.42]]"
  - evidence: requires_dist
    source: https://pypi.org/project/fastapi/0.133.1/
    target: "[[Release/starlette-0.43]]"
  - evidence: requires_dist
    source: https://pypi.org/project/fastapi/0.133.1/
    target: "[[Release/starlette-0.44]]"
  - evidence: requires_dist
    source: https://pypi.org/project/fastapi/0.133.1/
    target: "[[Release/starlette-0.45]]"
  - evidence: requires_dist
    source: https://pypi.org/project/fastapi/0.133.1/
    target: "[[Release/starlette-0.46]]"
  - evidence: requires_dist
    source: https://pypi.org/project/fastapi/0.133.1/
    target: "[[Release/starlette-0.47]]"
  - evidence: requires_dist
    source: https://pypi.org/project/fastapi/0.133.1/
    target: "[[Release/starlette-0.48]]"
  - evidence: requires_dist
    source: https://pypi.org/project/fastapi/0.133.1/
    target: "[[Release/starlette-0.49]]"
  - evidence: requires_dist
    source: https://pypi.org/project/fastapi/0.133.1/
    target: "[[Release/starlette-0.50]]"
  - evidence: requires_dist
    source: https://pypi.org/project/fastapi/0.133.1/
    target: "[[Release/starlette-0.51]]"
  - evidence: requires_dist
    source: https://pypi.org/project/fastapi/0.133.1/
    target: "[[Release/starlette-0.52]]"
  - evidence: requires_dist
    source: https://pypi.org/project/fastapi/0.133.1/
    target: "[[Release/typing-extensions-4.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/fastapi/0.133.1/
    target: "[[Release/typing-extensions-4.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/fastapi/0.133.1/
    target: "[[Release/typing-extensions-4.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/fastapi/0.133.1/
    target: "[[Release/typing-extensions-4.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/fastapi/0.133.1/
    target: "[[Release/typing-extensions-4.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/fastapi/0.133.1/
    target: "[[Release/typing-extensions-4.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/fastapi/0.133.1/
    target: "[[Release/typing-extensions-4.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/fastapi/0.133.1/
    target: "[[Release/typing-extensions-4.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/fastapi/0.133.1/
    target: "[[Release/typing-extensions-4.9]]"
NEXT:
  - "[[Release/fastapi-0.134]]"
RELEASE_OF:
  - "[[Product/fastapi]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/fastapi/0.133.1/
    spec: pydantic 2.7–2.14 (>=2.7.0)
    target: "[[Product/pydantic]]"
  - evidence: classifier
    source: https://pypi.org/project/fastapi/0.133.1/
    spec: Python 3.10–3.14
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/fastapi/0.133.1/
    spec: starlette 0.40–0.52 (>=0.40.0)
    target: "[[Product/starlette]]"
  - evidence: requires_dist
    source: https://pypi.org/project/fastapi/0.133.1/
    spec: typing-extensions 4.8–4.16 (>=4.8.0)
    target: "[[Product/typing-extensions]]"
UNDECLARED:
  - declared: Python 3.10, 3.11, 3.12, 3.13, 3.14
    source: https://pypi.org/project/fastapi/0.133.1/
    target: "[[Release/python-3.15]]"
  - declared: starlette >=0.40.0, written when 0.x was the newest
    source: https://pypi.org/project/fastapi/0.133.1/
    target: "[[Release/starlette-1.0]]"
  - declared: starlette >=0.40.0, written when 0.x was the newest
    source: https://pypi.org/project/fastapi/0.133.1/
    target: "[[Release/starlette-1.1]]"
  - declared: starlette >=0.40.0, written when 0.x was the newest
    source: https://pypi.org/project/fastapi/0.133.1/
    target: "[[Release/starlette-1.10]]"
  - declared: starlette >=0.40.0, written when 0.x was the newest
    source: https://pypi.org/project/fastapi/0.133.1/
    target: "[[Release/starlette-1.2]]"
  - declared: starlette >=0.40.0, written when 0.x was the newest
    source: https://pypi.org/project/fastapi/0.133.1/
    target: "[[Release/starlette-1.3]]"
  - declared: starlette >=0.40.0, written when 0.x was the newest
    source: https://pypi.org/project/fastapi/0.133.1/
    target: "[[Release/starlette-1.4]]"
  - declared: starlette >=0.40.0, written when 0.x was the newest
    source: https://pypi.org/project/fastapi/0.133.1/
    target: "[[Release/starlette-1.5]]"
  - declared: starlette >=0.40.0, written when 0.x was the newest
    source: https://pypi.org/project/fastapi/0.133.1/
    target: "[[Release/starlette-1.6]]"
  - declared: starlette >=0.40.0, written when 0.x was the newest
    source: https://pypi.org/project/fastapi/0.133.1/
    target: "[[Release/starlette-1.7]]"
  - declared: starlette >=0.40.0, written when 0.x was the newest
    source: https://pypi.org/project/fastapi/0.133.1/
    target: "[[Release/starlette-1.8]]"
  - declared: starlette >=0.40.0, written when 0.x was the newest
    source: https://pypi.org/project/fastapi/0.133.1/
    target: "[[Release/starlette-1.9]]"
---

FastAPI 0.133, latest patch 0.133.1, released 2026-02-24.
