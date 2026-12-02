---
type: Release
cycle: "3"
latest: 3.62.0
lts: false
name: openai-3
needs:
  - httpx2<3,>=2.12.0
  - jiter<1,>=0.16.0
product: openai
registry_source: https://pypi.org/project/openai/3.62.0/
released:
  __type: date
  value: 2026-08-12
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/openai/3.62.0/
    target: "[[Release/anyio-4.12.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/3.62.0/
    target: "[[Release/anyio-4.16.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/3.62.0/
    target: "[[Release/pydantic-1.10.24]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/3.62.0/
    target: "[[Release/pydantic-1.10.27]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/3.62.0/
    target: "[[Release/pydantic-2.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/3.62.0/
    target: "[[Release/pydantic-2.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/3.62.0/
    target: "[[Release/pydantic-2.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/3.62.0/
    target: "[[Release/pydantic-2.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/3.62.0/
    target: "[[Release/pydantic-2.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/3.62.0/
    target: "[[Release/pydantic-2.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/3.62.0/
    target: "[[Release/pydantic-2.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/3.62.0/
    target: "[[Release/pydantic-2.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/3.62.0/
    target: "[[Release/pydantic-2.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/3.62.0/
    target: "[[Release/pydantic-2.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/3.62.0/
    target: "[[Release/pydantic-2.9]]"
  - evidence: classifier
    source: https://pypi.org/project/openai/3.62.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/openai/3.62.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/openai/3.62.0/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/openai/3.62.0/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/openai/3.62.0/
    target: "[[Release/python-3.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/3.62.0/
    target: "[[Release/sniffio-0.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/3.62.0/
    target: "[[Release/sniffio-1.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/3.62.0/
    target: "[[Release/sniffio-1.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/3.62.0/
    target: "[[Release/sniffio-1.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/3.62.0/
    target: "[[Release/sniffio-1.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/3.62.0/
    target: "[[Release/typing-extensions-4.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/3.62.0/
    target: "[[Release/typing-extensions-4.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/3.62.0/
    target: "[[Release/typing-extensions-4.16]]"
RELEASE_OF:
  - "[[Product/openai]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/openai/3.62.0/
    spec: anyio 4.12.1–4.16.0 (<5,>=4.10.0)
    target: "[[Product/anyio]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/3.62.0/
    spec: pydantic 1.10.24–2.14 (!=2.0.*,!=2.1.*,!=2.2.*,!=2.3.*,<3,>=1.10.13)
    target: "[[Product/pydantic]]"
  - evidence: classifier
    source: https://pypi.org/project/openai/3.62.0/
    spec: Python 3.10–3.14
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/3.62.0/
    spec: sniffio 0.0–1.3 (any)
    target: "[[Product/sniffio]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/3.62.0/
    spec: typing-extensions 4.14–4.16 (<5,>=4.14)
    target: "[[Product/typing-extensions]]"
UNDECLARED:
  - declared: Python 3.10, 3.11, 3.12, 3.13, 3.14
    source: https://pypi.org/project/openai/3.62.0/
    target: "[[Release/python-3.15]]"
---

openai 3, latest patch 3.62.0, released 2026-08-12.
