---
type: Release
cycle: 1.53.1
latest: 1.53.1
lts: false
name: openai-1.53.1
needs:
  - cached-property; python_version < "3.8"
  - distro<2,>=1.7.0
  - jiter<1,>=0.4.0
product: openai
registry_source: https://pypi.org/project/openai/1.53.1/
released:
  __type: date
  value: 2023-11-06
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/anyio-3.6.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/anyio-3.7.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/anyio-4.12.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/anyio-4.16.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/anyio-4.5.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/httpx-0.23.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/httpx-0.23.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/httpx-0.24]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/httpx-0.25]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/httpx-0.26]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/httpx-0.27]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/httpx-0.28]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/httpx-0.29]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/pydantic-1.10.24]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/pydantic-1.10.27]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/pydantic-1.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/pydantic-2.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/pydantic-2.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/pydantic-2.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/pydantic-2.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/pydantic-2.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/pydantic-2.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/pydantic-2.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/pydantic-2.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/pydantic-2.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/pydantic-2.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/pydantic-2.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/pydantic-2.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/pydantic-2.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/pydantic-2.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/pydantic-2.9]]"
  - evidence: classifier
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/sniffio-0.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/sniffio-1.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/sniffio-1.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/sniffio-1.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/sniffio-1.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/tqdm-4.19]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/tqdm-4.20]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/tqdm-4.21]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/tqdm-4.22]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/tqdm-4.23]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/tqdm-4.24]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/tqdm-4.25]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/tqdm-4.26]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/tqdm-4.27]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/tqdm-4.28]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/tqdm-4.29]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/tqdm-4.30]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/tqdm-4.31]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/tqdm-4.32]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/tqdm-4.33]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/tqdm-4.34]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/tqdm-4.35]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/tqdm-4.36]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/tqdm-4.37]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/tqdm-4.38]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/tqdm-4.39]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/tqdm-4.40]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/tqdm-4.41]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/tqdm-4.42]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/tqdm-4.43]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/tqdm-4.44]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/tqdm-4.45]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/tqdm-4.46]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/tqdm-4.47]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/tqdm-4.48]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/tqdm-4.49]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/tqdm-4.50]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/tqdm-4.51]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/tqdm-4.52]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/tqdm-4.53]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/tqdm-4.54.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/tqdm-4.54.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/tqdm-4.55]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/tqdm-4.56]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/tqdm-4.57]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/tqdm-4.58]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/tqdm-4.59]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/tqdm-4.60]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/tqdm-4.61]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/tqdm-4.62]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/tqdm-4.63]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/tqdm-4.64]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/tqdm-4.65]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/tqdm-4.66]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/tqdm-4.67]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/tqdm-4.68.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/tqdm-4.68.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/tqdm-4.69]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/tqdm-4.70]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/typing-extensions-4.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/typing-extensions-4.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/typing-extensions-4.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/typing-extensions-4.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/typing-extensions-4.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/typing-extensions-4.16]]"
NEXT:
  - "[[Release/openai-1.109.1]]"
RELEASE_OF:
  - "[[Product/openai]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    spec: anyio 3.6.2–4.16.0 (<5,>=3.5.0)
    target: "[[Product/anyio]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    spec: httpx 0.23.0–0.29 (<1,>=0.23.0)
    target: "[[Product/httpx]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    spec: pydantic 1.9–2.14 (<3,>=1.9.0)
    target: "[[Product/pydantic]]"
  - evidence: classifier
    source: https://pypi.org/project/openai/1.53.1/
    spec: Python 3.7–3.12
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    spec: sniffio 0.0–1.3 (any)
    target: "[[Product/sniffio]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    spec: tqdm 4.19–4.70 (>4)
    target: "[[Product/tqdm]]"
  - evidence: requires_dist
    source: https://pypi.org/project/openai/1.53.1/
    spec: typing-extensions 4.11–4.16 (<5,>=4.11)
    target: "[[Product/typing-extensions]]"
UNDECLARED:
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/openai/1.53.1/
    target: "[[Release/python-3.15]]"
---

openai 1.53.1, latest patch 1.53.1, released 2023-11-06.
