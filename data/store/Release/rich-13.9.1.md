---
type: Release
cycle: 13.9.1
latest: 13.9.1
lts: false
name: rich-13.9.1
product: rich
registry_source: https://pypi.org/project/rich/13.9.1/
released:
  __type: date
  value: 2022-12-30
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/rich/13.9.1/
    target: "[[Release/markdown-it-py-2.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/13.9.1/
    target: "[[Release/markdown-it-py-3.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/13.9.1/
    target: "[[Release/pygments-2.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/13.9.1/
    target: "[[Release/pygments-2.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/13.9.1/
    target: "[[Release/pygments-2.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/13.9.1/
    target: "[[Release/pygments-2.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/13.9.1/
    target: "[[Release/pygments-2.17]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/13.9.1/
    target: "[[Release/pygments-2.18]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/13.9.1/
    target: "[[Release/pygments-2.19]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/13.9.1/
    target: "[[Release/pygments-2.20]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/13.9.1/
    target: "[[Release/pygments-2.21]]"
  - evidence: classifier
    source: https://pypi.org/project/rich/13.9.1/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/rich/13.9.1/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/rich/13.9.1/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/rich/13.9.1/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/rich/13.9.1/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/rich/13.9.1/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/13.9.1/
    target: "[[Release/typing-extensions-4.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/13.9.1/
    target: "[[Release/typing-extensions-4.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/13.9.1/
    target: "[[Release/typing-extensions-4.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/13.9.1/
    target: "[[Release/typing-extensions-4.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/13.9.1/
    target: "[[Release/typing-extensions-4.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/13.9.1/
    target: "[[Release/typing-extensions-4.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/13.9.1/
    target: "[[Release/typing-extensions-4.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/13.9.1/
    target: "[[Release/typing-extensions-4.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/13.9.1/
    target: "[[Release/typing-extensions-4.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/13.9.1/
    target: "[[Release/typing-extensions-4.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/13.9.1/
    target: "[[Release/typing-extensions-4.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/13.9.1/
    target: "[[Release/typing-extensions-4.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/13.9.1/
    target: "[[Release/typing-extensions-4.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/13.9.1/
    target: "[[Release/typing-extensions-4.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/13.9.1/
    target: "[[Release/typing-extensions-4.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/13.9.1/
    target: "[[Release/typing-extensions-4.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/13.9.1/
    target: "[[Release/typing-extensions-4.9]]"
NEXT:
  - "[[Release/rich-13.9.4]]"
RELEASE_OF:
  - "[[Product/rich]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/rich/13.9.1/
    spec: markdown-it-py 2.2–3.0 (>=2.2.0)
    target: "[[Product/markdown-it-py]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/13.9.1/
    spec: Pygments 2.13–2.21 (<3.0.0,>=2.13.0)
    target: "[[Product/pygments]]"
  - evidence: classifier
    source: https://pypi.org/project/rich/13.9.1/
    spec: Python 3.8–3.13
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/13.9.1/
    spec: typing-extensions 4.0–4.16 (<5.0,>=4.0.0)
    target: "[[Product/typing-extensions]]"
UNDECLARED:
  - declared: markdown-it-py >=2.2.0, written when 3.x was the newest
    source: https://pypi.org/project/rich/13.9.1/
    target: "[[Release/markdown-it-py-4.0]]"
  - declared: markdown-it-py >=2.2.0, written when 3.x was the newest
    source: https://pypi.org/project/rich/13.9.1/
    target: "[[Release/markdown-it-py-4.1]]"
  - declared: markdown-it-py >=2.2.0, written when 3.x was the newest
    source: https://pypi.org/project/rich/13.9.1/
    target: "[[Release/markdown-it-py-4.2]]"
  - declared: markdown-it-py >=2.2.0, written when 3.x was the newest
    source: https://pypi.org/project/rich/13.9.1/
    target: "[[Release/markdown-it-py-4.3]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/rich/13.9.1/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/rich/13.9.1/
    target: "[[Release/python-3.15]]"
---

rich 13.9.1, latest patch 13.9.1, released 2022-12-30.
