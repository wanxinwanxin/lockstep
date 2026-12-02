---
type: Release
cycle: "14"
latest: 14.3.4
lts: false
name: rich-14
product: rich
registry_source: https://pypi.org/project/rich/14.3.4/
released:
  __type: date
  value: 2025-03-30
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/rich/14.3.4/
    target: "[[Release/markdown-it-py-2.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/14.3.4/
    target: "[[Release/markdown-it-py-3.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/14.3.4/
    target: "[[Release/markdown-it-py-4.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/14.3.4/
    target: "[[Release/markdown-it-py-4.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/14.3.4/
    target: "[[Release/markdown-it-py-4.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/14.3.4/
    target: "[[Release/markdown-it-py-4.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/14.3.4/
    target: "[[Release/pygments-2.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/14.3.4/
    target: "[[Release/pygments-2.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/14.3.4/
    target: "[[Release/pygments-2.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/14.3.4/
    target: "[[Release/pygments-2.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/14.3.4/
    target: "[[Release/pygments-2.17]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/14.3.4/
    target: "[[Release/pygments-2.18]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/14.3.4/
    target: "[[Release/pygments-2.19]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/14.3.4/
    target: "[[Release/pygments-2.20]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/14.3.4/
    target: "[[Release/pygments-2.21]]"
  - evidence: classifier
    source: https://pypi.org/project/rich/14.3.4/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/rich/14.3.4/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/rich/14.3.4/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/rich/14.3.4/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/rich/14.3.4/
    target: "[[Release/python-3.14]]"
  - evidence: classifier
    source: https://pypi.org/project/rich/14.3.4/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/rich/14.3.4/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/rich-15]]"
RELEASE_OF:
  - "[[Product/rich]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/rich/14.3.4/
    spec: markdown-it-py 2.2–4.3 (>=2.2.0)
    target: "[[Product/markdown-it-py]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/14.3.4/
    spec: Pygments 2.13–2.21 (<3.0.0,>=2.13.0)
    target: "[[Product/pygments]]"
  - evidence: classifier
    source: https://pypi.org/project/rich/14.3.4/
    spec: Python 3.8–3.14
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12, 3.13, 3.14
    source: https://pypi.org/project/rich/14.3.4/
    target: "[[Release/python-3.15]]"
---

rich 14, latest patch 14.3.4, released 2025-03-30.
