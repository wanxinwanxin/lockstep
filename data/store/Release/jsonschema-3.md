---
type: Release
cycle: "3"
latest: 3.2.0
lts: false
name: jsonschema-3
needs:
  - functools32; python_version < "3"
  - pyrsistent>=0.14.0
product: jsonschema
registry_source: https://pypi.org/project/jsonschema/3.2.0/
released:
  __type: date
  value: 2019-02-24
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/jsonschema/3.2.0/
    target: "[[Release/attrs-17]]"
  - evidence: requires_dist
    source: https://pypi.org/project/jsonschema/3.2.0/
    target: "[[Release/attrs-18]]"
  - evidence: requires_dist
    source: https://pypi.org/project/jsonschema/3.2.0/
    target: "[[Release/attrs-19]]"
  - evidence: requires_dist
    source: https://pypi.org/project/jsonschema/3.2.0/
    target: "[[Release/importlib-metadata-0]]"
  - evidence: classifier
    source: https://pypi.org/project/jsonschema/3.2.0/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/jsonschema/3.2.0/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/jsonschema/3.2.0/
    target: "[[Release/python-3.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/jsonschema/3.2.0/
    target: "[[Release/six-1.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/jsonschema/3.2.0/
    target: "[[Release/six-1.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/jsonschema/3.2.0/
    target: "[[Release/six-1.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/jsonschema/3.2.0/
    target: "[[Release/six-1.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/jsonschema/3.2.0/
    target: "[[Release/six-1.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/jsonschema/3.2.0/
    target: "[[Release/six-1.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/jsonschema/3.2.0/
    target: "[[Release/six-1.17]]"
NEXT:
  - "[[Release/jsonschema-4.17.3]]"
RELEASE_OF:
  - "[[Product/jsonschema]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/jsonschema/3.2.0/
    spec: attrs 17–19 (>=17.4.0)
    target: "[[Product/attrs]]"
  - evidence: requires_dist
    source: https://pypi.org/project/jsonschema/3.2.0/
    spec: importlib-metadata 0 (any)
    target: "[[Product/importlib-metadata]]"
  - evidence: classifier
    source: https://pypi.org/project/jsonschema/3.2.0/
    spec: Python 3.6–3.8
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/jsonschema/3.2.0/
    spec: six 1.11–1.17 (>=1.11.0)
    target: "[[Product/six]]"
UNDECLARED:
  - declared: attrs >=17.4.0, written when 19.x was the newest
    source: https://pypi.org/project/jsonschema/3.2.0/
    target: "[[Release/attrs-20]]"
  - declared: attrs >=17.4.0, written when 19.x was the newest
    source: https://pypi.org/project/jsonschema/3.2.0/
    target: "[[Release/attrs-21]]"
  - declared: attrs >=17.4.0, written when 19.x was the newest
    source: https://pypi.org/project/jsonschema/3.2.0/
    target: "[[Release/attrs-22.1.0]]"
  - declared: attrs >=17.4.0, written when 19.x was the newest
    source: https://pypi.org/project/jsonschema/3.2.0/
    target: "[[Release/attrs-22.2.0]]"
  - declared: attrs >=17.4.0, written when 19.x was the newest
    source: https://pypi.org/project/jsonschema/3.2.0/
    target: "[[Release/attrs-23]]"
  - declared: attrs >=17.4.0, written when 19.x was the newest
    source: https://pypi.org/project/jsonschema/3.2.0/
    target: "[[Release/attrs-24.2.0]]"
  - declared: attrs >=17.4.0, written when 19.x was the newest
    source: https://pypi.org/project/jsonschema/3.2.0/
    target: "[[Release/attrs-24.3.0]]"
  - declared: attrs >=17.4.0, written when 19.x was the newest
    source: https://pypi.org/project/jsonschema/3.2.0/
    target: "[[Release/attrs-25.3.0]]"
  - declared: attrs >=17.4.0, written when 19.x was the newest
    source: https://pypi.org/project/jsonschema/3.2.0/
    target: "[[Release/attrs-25.4.0]]"
  - declared: attrs >=17.4.0, written when 19.x was the newest
    source: https://pypi.org/project/jsonschema/3.2.0/
    target: "[[Release/attrs-26]]"
  - declared: importlib-metadata any, written when 0.x was the newest
    source: https://pypi.org/project/jsonschema/3.2.0/
    target: "[[Release/importlib-metadata-1.0.0]]"
  - declared: importlib-metadata any, written when 0.x was the newest
    source: https://pypi.org/project/jsonschema/3.2.0/
    target: "[[Release/importlib-metadata-1.1.3]]"
  - declared: importlib-metadata any, written when 0.x was the newest
    source: https://pypi.org/project/jsonschema/3.2.0/
    target: "[[Release/importlib-metadata-1.7.0]]"
  - declared: importlib-metadata any, written when 0.x was the newest
    source: https://pypi.org/project/jsonschema/3.2.0/
    target: "[[Release/importlib-metadata-10]]"
  - declared: importlib-metadata any, written when 0.x was the newest
    source: https://pypi.org/project/jsonschema/3.2.0/
    target: "[[Release/importlib-metadata-2]]"
  - declared: importlib-metadata any, written when 0.x was the newest
    source: https://pypi.org/project/jsonschema/3.2.0/
    target: "[[Release/importlib-metadata-3]]"
  - declared: importlib-metadata any, written when 0.x was the newest
    source: https://pypi.org/project/jsonschema/3.2.0/
    target: "[[Release/importlib-metadata-4.13.0]]"
  - declared: importlib-metadata any, written when 0.x was the newest
    source: https://pypi.org/project/jsonschema/3.2.0/
    target: "[[Release/importlib-metadata-4.8.3]]"
  - declared: importlib-metadata any, written when 0.x was the newest
    source: https://pypi.org/project/jsonschema/3.2.0/
    target: "[[Release/importlib-metadata-5]]"
  - declared: importlib-metadata any, written when 0.x was the newest
    source: https://pypi.org/project/jsonschema/3.2.0/
    target: "[[Release/importlib-metadata-6.11.0]]"
  - declared: importlib-metadata any, written when 0.x was the newest
    source: https://pypi.org/project/jsonschema/3.2.0/
    target: "[[Release/importlib-metadata-6.7.0]]"
  - declared: importlib-metadata any, written when 0.x was the newest
    source: https://pypi.org/project/jsonschema/3.2.0/
    target: "[[Release/importlib-metadata-7]]"
  - declared: importlib-metadata any, written when 0.x was the newest
    source: https://pypi.org/project/jsonschema/3.2.0/
    target: "[[Release/importlib-metadata-8.5.0]]"
  - declared: importlib-metadata any, written when 0.x was the newest
    source: https://pypi.org/project/jsonschema/3.2.0/
    target: "[[Release/importlib-metadata-8.7.1]]"
  - declared: importlib-metadata any, written when 0.x was the newest
    source: https://pypi.org/project/jsonschema/3.2.0/
    target: "[[Release/importlib-metadata-8.9.0]]"
  - declared: importlib-metadata any, written when 0.x was the newest
    source: https://pypi.org/project/jsonschema/3.2.0/
    target: "[[Release/importlib-metadata-9.0.1]]"
  - declared: importlib-metadata any, written when 0.x was the newest
    source: https://pypi.org/project/jsonschema/3.2.0/
    target: "[[Release/importlib-metadata-9.1.0]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/jsonschema/3.2.0/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/jsonschema/3.2.0/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/jsonschema/3.2.0/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/jsonschema/3.2.0/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/jsonschema/3.2.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/jsonschema/3.2.0/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/jsonschema/3.2.0/
    target: "[[Release/python-3.9]]"
---

jsonschema 3, latest patch 3.2.0, released 2019-02-24.
