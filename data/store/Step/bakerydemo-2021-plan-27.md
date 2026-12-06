---
type: Step
action: upgrade
breaking:
  - |-
    python-3.10: Python 3.10 removed the collections aliases of the abstract base classes (collections.Mapping and others; use collections.abc), which old packages import (https://docs.python.org/3/whatsnew/3.10.html#removed)
  - |-
    python-3.12: Python 3.12 removed distutils, imp, asynchat and asyncore (https://docs.python.org/3/whatsnew/3.12.html)
bumps: []
edits: []
lockstep: false
major: []
n: 27
name: bakerydemo-2021-plan-27
outside_test:
  - |-
    boto3 1.9.189 declares Python 3.3, 3.4, 3.5, 3.6, 3.7 (classifier): 3.12 is newer than it says
  - |-
    botocore 1.12.253 declares Python 3.3, 3.4, 3.5, 3.6, 3.7 (classifier): 3.12 is newer than it says
  - |-
    dj-database-url 0.4.1 declares Python 3.2, 3.3, 3.4, 3.5 (classifier): 3.12 is newer than it says
  - |-
    django-cache-url 2.0.0 declares Python 3.3, 3.4, 3.5 (classifier): 3.12 is newer than it says
  - |-
    django-dotenv 1.4.1 declares Python 3.2, 3.3, 3.4 (classifier): 3.12 is newer than it says
  - |-
    django-redis 4.11.0 declares Python 3.5, 3.6, 3.7, 3.8 (classifier): 3.12 is newer than it says
  - |-
    elasticsearch 5.5.3 declares Python 3.2, 3.3, 3.4, 3.5, 3.6 (classifier): 3.12 is newer than it says
  - |-
    google-cloud-storage 1.20.0 declares Python 3.5, 3.6, 3.7 (classifier): 3.12 is newer than it says
resolver: ok
resolver_detail: |-
  uv finds a version for every pin (resolution only: nothing installed or imported)
status: todo
summary: "Upgrade: Python 3.8 → 3.12"
track: server
unchecked_pins:
  - aws-requests-auth 0.4.0 says nothing about which Python it supports
  - uwsgi 2.0.31 says nothing about which Python it supports
untested: false
unverified: false
why: |-
  Python 3.8 is past end of life (2024-10-07). Must happen before step 28: WhiteNoise 6.12.0 does not support Python 3.8 (declares Python 3.10–3.14; evidence: classifier). Breaking release: Python 3.10 removed the collections aliases of the abstract base classes (collections.Mapping and others; use collections.abc), which old packages import. The packages declare it compatible, but your code may have to change; test this step. Breaking release: Python 3.12 removed distutils, imp, asynchat and asyncore. The packages declare it compatible, but your code may have to change; test this step.
BECAUSE:
  - reason: |-
      breaking release: Python 3.10 removed the collections aliases of the abstract base classes (collections.Mapping and others; use collections.abc), which old packages import
    source: https://docs.python.org/3/whatsnew/3.10.html#removed
    target: "[[Release/python-3.10]]"
  - reason: "breaking release: Python 3.12 removed distutils, imp, asynchat and asyncore"
    source: https://docs.python.org/3/whatsnew/3.12.html
    target: "[[Release/python-3.12]]"
  - reason: end of life 2024-10-07
    source: https://endoflife.date/python
    target: "[[Release/python-3.8]]"
  - reason: WhiteNoise 6.12 does not support Python 3.8
    source: https://pypi.org/project/whitenoise/6.12.0/
    target: "[[Release/whitenoise-6.12]]"
FROM:
  - "[[Release/python-3.8]]"
MOVES:
  - from: python-3.8
    lockstep: false
    target: "[[Release/python-3.12]]"
THEN:
  - "[[Step/bakerydemo-2021-plan-28]]"
---

Why now:
- Python 3.8 is past end of life (2024-10-07).
- Must happen before step 28: WhiteNoise 6.12.0 does not support Python 3.8 (declares Python 3.10–3.14; evidence: classifier).
- Breaking release: Python 3.10 removed the collections aliases of the abstract base classes (collections.Mapping and others; use collections.abc), which old packages import. The packages declare it compatible, but your code may have to change; test this step.
- Breaking release: Python 3.12 removed distutils, imp, asynchat and asyncore. The packages declare it compatible, but your code may have to change; test this step.

Declared compatible:
- Django 4.2.30 supports Python 3.12 (classifier).
- django-storages 1.14.6 supports Python 3.12 (classifier).
- psycopg2 (source build) 2.9.9 supports Python 3.12 (classifier).
- Wagtail 6.2.4 supports Python 3.12 (classifier).
- WhiteNoise 6.7.0 supports Python 3.12 (classifier).

Test (pins outside the graph, or set aside):
- boto3 1.9.189 declares Python 3.3, 3.4, 3.5, 3.6, 3.7 (classifier): 3.12 is newer than it says
- botocore 1.12.253 declares Python 3.3, 3.4, 3.5, 3.6, 3.7 (classifier): 3.12 is newer than it says
- dj-database-url 0.4.1 declares Python 3.2, 3.3, 3.4, 3.5 (classifier): 3.12 is newer than it says
- django-cache-url 2.0.0 declares Python 3.3, 3.4, 3.5 (classifier): 3.12 is newer than it says
- django-dotenv 1.4.1 declares Python 3.2, 3.3, 3.4 (classifier): 3.12 is newer than it says
- django-redis 4.11.0 declares Python 3.5, 3.6, 3.7, 3.8 (classifier): 3.12 is newer than it says
- elasticsearch 5.5.3 declares Python 3.2, 3.3, 3.4, 3.5, 3.6 (classifier): 3.12 is newer than it says
- google-cloud-storage 1.20.0 declares Python 3.5, 3.6, 3.7 (classifier): 3.12 is newer than it says

Not checked (pins outside the graph):
- aws-requests-auth 0.4.0 says nothing about which Python it supports
- uwsgi 2.0.31 says nothing about which Python it supports

Resolver:
- uv finds a version for every pin (resolution only: nothing installed or imported)
