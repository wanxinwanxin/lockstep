# Coverage: how much of what real repos pin can Lockstep check?

Measured by [`scripts/coverage.py`](../scripts/coverage.py). A package counts when a repo's manifests
(requirements, pyproject, Pipfile, setup.cfg, package.json) declare it with a version or a range; it is
covered when the scan resolves that version to a release line in the graph. Packages outside the catalog,
and versions older than the graph's lines, are not covered. Transitive pins in pip-compiled requirements
count too. Since Dec 2, plans also check pins outside the graph at each step, by their own PyPI metadata
and with uv (docs/planner.md); covered here means the graph itself plans the package.

| Repo | Dec 1, before | Dec 1, widened | Dec 2, + plugins |
|---|---|---|---|
| `testdrivenio/django-on-docker@19554beaf1` | 3 of 3 | 3 of 3 | 3 of 3 |
| `wagtail/bakerydemo@7803f451d2` | 5 of 16 | 9 of 16 | 9 of 16 |
| `testdrivenio/flask-on-docker@957eb97a1c` | 3 of 4 | 4 of 4 | 4 of 4 |
| `testdrivenio/flask-react-aws@aa77294b5d` | 6 of 31 | 18 of 31 | 21 of 31 |
| `testdrivenio/django-celery-project@c8d516ac6e` | 9 of 19 | 11 of 19 | 13 of 19 |
| `CTFd/CTFd@2.5.0` | 7 of 62 | 28 of 62 | 30 of 62 |
| `Netflix/dispatch@v20200702` | 2 of 49 | 11 of 49 | 11 of 49 |
| `PostHog/posthog@1.10.0` | 14 of 170 | 66 of 170 | 71 of 170 |
| `sahat/hackathon-starter@6.0.0` | 3 of 67 | 23 of 67 | 23 of 67 |
| `wger-project/wger@2.0` | 8 of 33 | 13 of 33 | 16 of 33 |
| `nsidnev/fastapi-realworld-example-app@9f1be60d9e` | 4 of 28 | 12 of 28 | 12 of 28 |
| `miguelgrinberg/microblog@a975ef6486` | 6 of 53 | 34 of 53 | 39 of 53 |
| **All 12 repos** | **70 of 535 (13%)** | **232 of 535 (43%)** | **252 of 535 (47%)** |

## Holdout: repos that played no part in choosing the packages

Rule 1 of the widening used the 12 repos above, so their gain is flattering. These 6 2018–21 repos were
picked afterwards and measured with each catalog:

| Repo | Dec 1, before | Dec 1, widened | Dec 2, + plugins |
|---|---|---|---|
| `taigaio/taiga-back@6.0.0` | 6 of 79 | 27 of 79 | 29 of 79 |
| `healthchecks/healthchecks@v1.19.0` | 3 of 8 | 4 of 8 | 5 of 8 |
| `mdn/django-locallibrary-tutorial@02132ec8ed` | 4 of 6 | 5 of 6 | 5 of 6 |
| `gothinkster/flask-realworld-example-app@4b95fb2227` | 0 of 2 | 0 of 2 | 0 of 2 |
| `gothinkster/node-express-realworld-example-app@ba04b70c31` | 1 of 20 | 9 of 20 | 9 of 20 |
| `testdrivenio/fastapi-tdd-docker@ec51c24ec3` | 4 of 13 | 8 of 13 | 8 of 13 |
| **All 6** | **18 of 128 (14%)** | **53 of 128 (41%)** | **56 of 128 (44%)** |

The widening (`scripts/widen_catalog.py`) adds packages by rule, not by hand: on Dec 1 those pinned in
at least 2 of these repos, the 100 most-downloaded PyPI packages, common Express and React dependencies,
and Neo4j's drivers; on Dec 2 the 100 most-downloaded Django and Flask plugins that existed before 2022
(their metadata names Django or Flask). Every edge still comes from the registries. Still uncovered, most
common first:

black (3), sass (2), aws-requests-auth (1), django-cache-url (1), django-dotenv (1), elasticsearch (1), google-cloud-storage (1), uwsgi (1), wagtailfontawesome (1), @testing-library/jest-dom (1), @testing-library/react (1), @testing-library/user-event (1), eslint-config-standard-jsx (1), formik (1), react-modal (1), web-vitals (1), yup (1), pytest-xdist (1), channels-redis (1), coverage (1), django-capture-on-commit-callbacks (1), factory-boy (1), flower (1), pytest-factoryboy (1), @babel/polyfill (1), bootstrap-multimodal (1), codemirror (1), eslint (1), event-source-polyfill (1), howler (1), markdown-it (1), moment-timezone (1), nunjucks (1), optimize-css-assets-webpack-plugin (1), plotly.js-basic-dist (1), remove-strict-webpack-plugin (1), string-replace-loader (1), swagger-js-codegen (1), to-string-loader (1), typeface-lato (1)
