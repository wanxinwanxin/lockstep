---
type: Release
cycle: "1"
latest: 1.3.1
lts: false
name: rich-1
needs:
  - colorama<0.5.0,>=0.4.0
  - commonmark<0.10.0,>=0.9.0
  - dataclasses<0.8,>=0.7; python_version >= "3.6" and python_version < "3.7"
  - pprintpp<0.5.0,>=0.4.0
product: rich
registry_source: https://pypi.org/project/rich/1.3.1/
released:
  __type: date
  value: 2020-05-03
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/rich/1.3.1/
    target: "[[Release/pygments-2.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/1.3.1/
    target: "[[Release/pygments-2.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/1.3.1/
    target: "[[Release/pygments-2.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/1.3.1/
    target: "[[Release/pygments-2.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/1.3.1/
    target: "[[Release/pygments-2.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/1.3.1/
    target: "[[Release/pygments-2.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/1.3.1/
    target: "[[Release/pygments-2.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/1.3.1/
    target: "[[Release/pygments-2.17]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/1.3.1/
    target: "[[Release/pygments-2.18]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/1.3.1/
    target: "[[Release/pygments-2.19]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/1.3.1/
    target: "[[Release/pygments-2.20]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/1.3.1/
    target: "[[Release/pygments-2.21]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/1.3.1/
    target: "[[Release/pygments-2.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/1.3.1/
    target: "[[Release/pygments-2.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/1.3.1/
    target: "[[Release/pygments-2.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/1.3.1/
    target: "[[Release/pygments-2.9]]"
  - evidence: classifier
    source: https://pypi.org/project/rich/1.3.1/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/rich/1.3.1/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/rich/1.3.1/
    target: "[[Release/python-3.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/1.3.1/
    target: "[[Release/typing-extensions-3.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/1.3.1/
    target: "[[Release/typing-extensions-3.7.4.3]]"
NEXT:
  - "[[Release/rich-2]]"
RELEASE_OF:
  - "[[Product/rich]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/rich/1.3.1/
    spec: Pygments 2.6–2.21 (<3.0.0,>=2.6.0)
    target: "[[Product/pygments]]"
  - evidence: classifier
    source: https://pypi.org/project/rich/1.3.1/
    spec: Python 3.6–3.8
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/rich/1.3.1/
    spec: typing-extensions 3.7.4.3–3.10 (<4.0.0,>=3.7.4)
    target: "[[Product/typing-extensions]]"
UNDECLARED:
  - declared: Python 3.6, 3.7, 3.8
    source: https://pypi.org/project/rich/1.3.1/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.6, 3.7, 3.8
    source: https://pypi.org/project/rich/1.3.1/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.6, 3.7, 3.8
    source: https://pypi.org/project/rich/1.3.1/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.6, 3.7, 3.8
    source: https://pypi.org/project/rich/1.3.1/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.6, 3.7, 3.8
    source: https://pypi.org/project/rich/1.3.1/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.6, 3.7, 3.8
    source: https://pypi.org/project/rich/1.3.1/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.6, 3.7, 3.8
    source: https://pypi.org/project/rich/1.3.1/
    target: "[[Release/python-3.9]]"
---

rich 1, latest patch 1.3.1, released 2020-05-03.
