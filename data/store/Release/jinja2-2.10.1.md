---
type: Release
cycle: 2.10.1
latest: 2.10.1
lts: false
name: jinja2-2.10.1
product: jinja2
registry_source: https://pypi.org/project/jinja2/2.10.1/
released:
  __type: date
  value: 2017-11-08
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/jinja2/2.10.1/
    target: "[[Release/markupsafe-1.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/jinja2/2.10.1/
    target: "[[Release/markupsafe-1.1]]"
  - evidence: classifier
    source: https://pypi.org/project/jinja2/2.10.1/
    target: "[[Release/python-3.6]]"
NEXT:
  - "[[Release/jinja2-2.10.3]]"
RELEASE_OF:
  - "[[Product/jinja2]]"
REQUIRES:
  - evidence: changelog
    source: https://jinja.palletsprojects.com/en/stable/changes/#version-3-0-0
    spec: MarkupSafe 1.0–1.1 (MarkupSafe 2.1 removed soft_unicode, which Jinja2 before 3.0 imports; Jinja2 3.0.0 is the first release for MarkupSafe 2.1)
    target: "[[Product/markupsafe]]"
  - evidence: changelog
    source: https://jinja.palletsprojects.com/en/stable/changes/#version-2-10-2
    spec: Python 3.6 (Python 3.10 removed the collections aliases of the abstract base classes (collections.Mapping and others), which it imports; Jinja2 2.10.2 is the first release for Python 3.10)
    target: "[[Product/python]]"
UNDECLARED:
  - declared: MarkupSafe >=0.23, written when 1.x was the newest
    source: https://pypi.org/project/jinja2/2.10.1/
    target: "[[Release/markupsafe-2.0]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/jinja2/2.10.1/
    target: "[[Release/python-3.7]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/jinja2/2.10.1/
    target: "[[Release/python-3.8]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/jinja2/2.10.1/
    target: "[[Release/python-3.9]]"
---

Jinja2 2.10.1, latest patch 2.10.1, released 2017-11-08.
