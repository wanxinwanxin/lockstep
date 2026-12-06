---
type: Step
action: upgrade
breaking: []
bumps:
  - |-
    pillow (unpinned) → 9.5.0: Wagtail 4.2 runs with Pillow 6.0–9.5 (the graph); left unpinned, pip installs Pillow 10.4.0, and Pillow 10.0 is a breaking release that Wagtail 4.2 predates (Pillow 10 removed deprecated constants and methods, such as Image.ANTIALIAS): capped below it
edits:
  - pillow==9.5.0
lockstep: false
major: []
n: 13
name: bakerydemo-2021-plan-13
outside_test:
  - |-
    boto3 1.9.189 declares Python 3.3, 3.4, 3.5, 3.6, 3.7 (classifier): 3.8 is newer than it says
  - |-
    botocore 1.12.253 declares Python 3.3, 3.4, 3.5, 3.6, 3.7 (classifier): 3.8 is newer than it says
  - |-
    dj-database-url 0.4.1 declares Python 3.2, 3.3, 3.4, 3.5 (classifier): 3.8 is newer than it says
  - |-
    django-cache-url 2.0.0 declares Python 3.3, 3.4, 3.5 (classifier): 3.8 is newer than it says
  - |-
    django-dotenv 1.4.1 declares Python 3.2, 3.3, 3.4 (classifier): 3.8 is newer than it says
  - |-
    elasticsearch 5.5.3 declares Python 3.2, 3.3, 3.4, 3.5, 3.6 (classifier): 3.8 is newer than it says
  - |-
    google-cloud-storage 1.20.0 declares Python 3.5, 3.6, 3.7 (classifier): 3.8 is newer than it says
resolver: ok
resolver_detail: |-
  uv finds a version for every pin (resolution only: nothing installed or imported)
status: todo
summary: "Upgrade: Python 3.7 → 3.8"
track: server
unchecked_pins:
  - aws-requests-auth 0.4.0 says nothing about which Python it supports
  - uwsgi 2.0.31 says nothing about which Python it supports
untested: false
unverified: false
why: |-
  Python 3.7 is past end of life (2023-06-27). Must happen before step 14: Django 4.0.10 does not support Python 3.7 (declares Python 3.8–3.10; evidence: classifier).
BECAUSE:
  - reason: Django 4.0 does not support Python 3.7
    source: https://pypi.org/project/django/4.0.10/
    target: "[[Release/django-4.0]]"
  - reason: end of life 2023-06-27
    source: https://endoflife.date/python
    target: "[[Release/python-3.7]]"
FROM:
  - "[[Release/python-3.7]]"
MOVES:
  - from: python-3.7
    lockstep: false
    target: "[[Release/python-3.8]]"
THEN:
  - "[[Step/bakerydemo-2021-plan-14]]"
---

Pin:
- pillow==9.5.0

Why now:
- Python 3.7 is past end of life (2023-06-27).
- Must happen before step 14: Django 4.0.10 does not support Python 3.7 (declares Python 3.8–3.10; evidence: classifier).

Declared compatible:
- Django 3.2.25 supports Python 3.8 (classifier).
- django-storages 1.13.2 supports Python 3.8 (classifier).
- psycopg2 (source build) 2.9.9 supports Python 3.8 (classifier).
- Wagtail 4.2.4 supports Python 3.8 (classifier).
- WhiteNoise 6.0.0 supports Python 3.8 (classifier).

Raises pins outside the graph:
- pillow (unpinned) → 9.5.0: Wagtail 4.2 runs with Pillow 6.0–9.5 (the graph); left unpinned, pip installs Pillow 10.4.0, and Pillow 10.0 is a breaking release that Wagtail 4.2 predates (Pillow 10 removed deprecated constants and methods, such as Image.ANTIALIAS): capped below it

Test (pins outside the graph, or set aside):
- boto3 1.9.189 declares Python 3.3, 3.4, 3.5, 3.6, 3.7 (classifier): 3.8 is newer than it says
- botocore 1.12.253 declares Python 3.3, 3.4, 3.5, 3.6, 3.7 (classifier): 3.8 is newer than it says
- dj-database-url 0.4.1 declares Python 3.2, 3.3, 3.4, 3.5 (classifier): 3.8 is newer than it says
- django-cache-url 2.0.0 declares Python 3.3, 3.4, 3.5 (classifier): 3.8 is newer than it says
- django-dotenv 1.4.1 declares Python 3.2, 3.3, 3.4 (classifier): 3.8 is newer than it says
- elasticsearch 5.5.3 declares Python 3.2, 3.3, 3.4, 3.5, 3.6 (classifier): 3.8 is newer than it says
- google-cloud-storage 1.20.0 declares Python 3.5, 3.6, 3.7 (classifier): 3.8 is newer than it says

Not checked (pins outside the graph):
- aws-requests-auth 0.4.0 says nothing about which Python it supports
- uwsgi 2.0.31 says nothing about which Python it supports

Resolver:
- uv finds a version for every pin (resolution only: nothing installed or imported)
