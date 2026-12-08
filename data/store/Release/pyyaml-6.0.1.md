---
type: Release
breaking: |-
  PyYAML 6.0 always requires the Loader argument of yaml.load(): yaml.load(stream) fails (use yaml.safe_load, or pass Loader=)
breaking_source: https://github.com/yaml/pyyaml/blob/main/CHANGES
cycle: 6.0.1
latest: 6.0.1
lts: false
name: pyyaml-6.0.1
product: pyyaml
registry_source: https://pypi.org/project/pyyaml/6.0.1/
released:
  __type: date
  value: 2021-10-13
COMPATIBLE_WITH:
  - evidence: wheel
    source: https://pypi.org/project/pyyaml/6.0.1/
    target: "[[Release/python-3.10]]"
  - evidence: wheel
    source: https://pypi.org/project/pyyaml/6.0.1/
    target: "[[Release/python-3.11]]"
  - evidence: wheel
    source: https://pypi.org/project/pyyaml/6.0.1/
    target: "[[Release/python-3.12]]"
  - evidence: wheel
    source: https://pypi.org/project/pyyaml/6.0.1/
    target: "[[Release/python-3.6]]"
  - evidence: wheel
    source: https://pypi.org/project/pyyaml/6.0.1/
    target: "[[Release/python-3.7]]"
  - evidence: wheel
    source: https://pypi.org/project/pyyaml/6.0.1/
    target: "[[Release/python-3.8]]"
  - evidence: wheel
    source: https://pypi.org/project/pyyaml/6.0.1/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/pyyaml-6.0.3]]"
RELEASE_OF:
  - "[[Product/pyyaml]]"
REQUIRES:
  - evidence: wheel
    source: https://pypi.org/project/pyyaml/6.0.1/
    spec: Python 3.6–3.12
    target: "[[Product/python]]"
---

PyYAML 6.0.1, latest patch 6.0.1, released 2021-10-13. Breaking release: PyYAML 6.0 always requires the Loader argument of yaml.load(): yaml.load(stream) fails (use yaml.safe_load, or pass Loader=) (https://github.com/yaml/pyyaml/blob/main/CHANGES).
