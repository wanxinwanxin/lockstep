---
type: Step
action: upgrade
breaking:
  - |-
    python-3.12: Python 3.12 removed distutils, imp, asynchat and asyncore (https://docs.python.org/3/whatsnew/3.12.html)
bumps: []
edits: []
lockstep: false
major: []
n: 36
name: bakerydemo-2021-plan-36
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
summary: "Upgrade: Python 3.10 → 3.12"
track: server
unchecked_pins:
  - aws-requests-auth 0.4.0 says nothing about which Python it supports
  - uwsgi 2.0.31 says nothing about which Python it supports
untested: false
unverified: false
why: |-
  Python 3.10 is past end of life (2026-10-01). Breaking release: Python 3.12 removed distutils, imp, asynchat and asyncore. The packages declare it compatible, but your code may have to change; test this step.
BECAUSE:
  - reason: end of life 2026-10-01
    source: https://endoflife.date/python
    target: "[[Release/python-3.10]]"
  - reason: "breaking release: Python 3.12 removed distutils, imp, asynchat and asyncore"
    source: https://docs.python.org/3/whatsnew/3.12.html
    target: "[[Release/python-3.12]]"
FROM:
  - "[[Release/python-3.10]]"
MOVES:
  - from: python-3.10
    lockstep: false
    target: "[[Release/python-3.12]]"
---

Why now:
- Python 3.10 is past end of life (2026-10-01).
- Breaking release: Python 3.12 removed distutils, imp, asynchat and asyncore. The packages declare it compatible, but your code may have to change; test this step.

Declared compatible:
- Django 5.2.19 supports Python 3.12 (classifier).
- django-storages 1.14.6 supports Python 3.12 (classifier).
- psycopg2 (source build) 2.9.9 supports Python 3.12 (classifier).
- Wagtail 7.4.4 supports Python 3.12 (classifier).
- WhiteNoise 6.12.0 supports Python 3.12 (classifier).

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
