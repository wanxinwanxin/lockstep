---
type: Release
cycle: "11"
latest: 11.2.0
lts: false
name: rich-11
needs:
  - colorama<0.5.0,>=0.4.0
  - commonmark<0.10.0,>=0.9.0
  - dataclasses<0.9,>=0.7; python_version < "3.7"
product: rich
registry_source: https://pypi.org/project/rich/11.2.0/
released:
  __type: date
  value: 2022-01-09
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/rich/11.2.0/
    target: "[[Release/pygments-2.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/11.2.0/
    target: "[[Release/pygments-2.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/11.2.0/
    target: "[[Release/pygments-2.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/11.2.0/
    target: "[[Release/pygments-2.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/11.2.0/
    target: "[[Release/pygments-2.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/11.2.0/
    target: "[[Release/pygments-2.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/11.2.0/
    target: "[[Release/pygments-2.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/11.2.0/
    target: "[[Release/pygments-2.17]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/11.2.0/
    target: "[[Release/pygments-2.18]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/11.2.0/
    target: "[[Release/pygments-2.19]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/11.2.0/
    target: "[[Release/pygments-2.20]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/11.2.0/
    target: "[[Release/pygments-2.21]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/11.2.0/
    target: "[[Release/pygments-2.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/11.2.0/
    target: "[[Release/pygments-2.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/11.2.0/
    target: "[[Release/pygments-2.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/11.2.0/
    target: "[[Release/pygments-2.9]]"
  - evidence: classifier
    source: https://pypi.org/project/rich/11.2.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/rich/11.2.0/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/rich/11.2.0/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/rich/11.2.0/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/rich/11.2.0/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/11.2.0/
    target: "[[Release/typing-extensions-3.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/11.2.0/
    target: "[[Release/typing-extensions-3.7.4.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/11.2.0/
    target: "[[Release/typing-extensions-4.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/11.2.0/
    target: "[[Release/typing-extensions-4.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/11.2.0/
    target: "[[Release/typing-extensions-4.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/11.2.0/
    target: "[[Release/typing-extensions-4.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/11.2.0/
    target: "[[Release/typing-extensions-4.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/11.2.0/
    target: "[[Release/typing-extensions-4.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/11.2.0/
    target: "[[Release/typing-extensions-4.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/11.2.0/
    target: "[[Release/typing-extensions-4.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/11.2.0/
    target: "[[Release/typing-extensions-4.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/11.2.0/
    target: "[[Release/typing-extensions-4.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/11.2.0/
    target: "[[Release/typing-extensions-4.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/11.2.0/
    target: "[[Release/typing-extensions-4.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/11.2.0/
    target: "[[Release/typing-extensions-4.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/11.2.0/
    target: "[[Release/typing-extensions-4.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/11.2.0/
    target: "[[Release/typing-extensions-4.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/11.2.0/
    target: "[[Release/typing-extensions-4.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/11.2.0/
    target: "[[Release/typing-extensions-4.9]]"
NEXT:
  - "[[Release/rich-12]]"
RELEASE_OF:
  - "[[Product/rich]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/rich/11.2.0/
    spec: Pygments 2.6–2.21 (<3.0.0,>=2.6.0)
    target: "[[Product/pygments]]"
  - evidence: classifier
    source: https://pypi.org/project/rich/11.2.0/
    spec: Python 3.6–3.10
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/11.2.0/
    spec: typing-extensions 3.7.4.3–4.16 (<5.0,>=3.7.4)
    target: "[[Product/typing-extensions]]"
UNDECLARED:
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/rich/11.2.0/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/rich/11.2.0/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/rich/11.2.0/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/rich/11.2.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/rich/11.2.0/
    target: "[[Release/python-3.15]]"
---

rich 11, latest patch 11.2.0, released 2022-01-09.
