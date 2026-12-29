# Portfolio audit — 29 December 2026

Scope: `MindDevastation/task-manager`, exact develop base `e6b625a83e9da0d9b79712d254b764e51a814896`. Local branch `dev/portfolio-task-manager-hardening`. Related `task-manager-deploy` develop base `e7c05149f5a949de856b869a10b656d282691cea` is a derivative: matching model semantics, identical flawed authorization/dashboard logic, different split dev/prod settings. The deploy default main has only a stub README. No deploy code was changed by this source branch; no claim that it is repaired.

## Reproduced and repaired

- Logged-in dashboard tried queryset methods on a request parameter (`AttributeError`). Fixed common scoped query and repeated priority parsing.
- Task list was not protected, staff could not see unassigned tasks, task priority and pending filters did not match the UI. Fixed.
- Direct object routes allowed unauthenticated and unrelated task reads/status mutations. Staff-only create/edit/delete, worker-scoped detail/toggle, CSRF regression checks and one SQL update now constrain the demo.
- Worker directory exposed records to anonymous users; detail used a nonexistent related name. Fixed directory/profile scope and relationship.
- Delete used invalid reverse namespace; duplicate route namespace warning; hidden role-dependent controls were corrected. Old accidental `/tasks/tasks/...` duplicate paths are removed; use canonical `/tasks/...`.
- A previous toggle test posted to the detail URL and asserted no change. It now exercises the actual POST toggle route and verifies a state change.
- Removed legacy weak key generation in production; production fails closed on missing/weak keys or wildcard host; secure cookies/HTTPS and no default password reset token logging. Docker development path no longer uses root, build-time migrations, host bind-mount or reload mode. Runtime Docker remains unverified.
- Django moved from 4.2 (unsupported since 7 April 2026) to tested LTS 5.2.20. Official series/support: https://www.djangoproject.com/download/ ; deployment security: https://docs.djangoproject.com/en/5.2/howto/deployment/checklist/ .

## Evidence

- Original pinned environment: Python 3.12.16, Django 4.2, original 12/12 tests PASS; namespace warning. The test suite missed real access defects.
- Added initial 9 regression tests on unchanged base: exit 1, eleven failing assertions/subcases and two error cases. An unauthenticated status POST altered the synthetic test database; private worker profile/dashboard requests raised exceptions. No production data used.
- First local checkpoint `cd31591872e6c9be69313e184e8774478797003a`: 24/24 tests PASS on original requirements.
- Django 5.2.20 compatibility retest: 24/24 PASS. With production-settings regression tests: 27/27 PASS, `makemigrations --check --dry-run` no changes, `pip check` no broken requirements; `sh -n entrypoint.sh` and `bash -n build.sh` passed.
- Production `check --deploy` with random secret and placeholder host: two warnings W005 and W021 remain for HSTS subdomains/preload; not enabled automatically because domain ownership and subdomain HTTPS coverage were not established.
- Local Gunicorn/WSGI with migrated temporary SQLite, 644 static files copied: HTTP login 200, unauthenticated task list 302 to `/accounts/login/?next=/tasks/`, local CSS 200. Intentional process cleanup returned shell exit 143 after these checks. No public hosting, fixture data or real user credential used.
- Docker executable unavailable; image build, compose validation, production database, Render hosting, mail and public HTTPS NOT_RUN. Dependency-wide CVE scan NOT_RUN. Local source testing does not imply production security or sale readiness.
- Remote branch creation returned HTTP 403 `Resource not accessible by integration`; source base remain intact, no remote branch/push/PR or release verified. Rollback: retain original develop SHA and discard isolated local branch; no main/develop modification.

## Commercial gate — HOLD

The project demonstrates Django ORM/custom auth, access checks, task management, filters, deployment documentation, and regression testing. Suitable for a code portfolio or supervised internal demo. Not ready for commercial sale or hosted client data: third-party dashboard template includes MIT-labelled AppSeed license plus listed redistribution limitations; Creative Tim fonts/images/marks and project code ownership need individual rights verification. The upstream starter source is https://github.com/app-generator/django-corporate-dashboard . Do not imply that MIT automatically licenses every bundled asset or allows theme resale. Additional gates: current dependency CVE audit; registration/login/logout/password reset and admin permission review; reliable production database, backups, monitoring, rate limiting, HTTPS/proxy setup, independent browser/role accessibility QA. No real revenue or client validation.

## Main-review safety note

The final local main-review tree omits the existing demo fixture (20 synthetic workers, including 3 staff and 1 superuser, all using example-domain emails and known demo credentials). The parent public develop history is preserved, so historical records remain public; no credentials are added to the current default tree. The supported demo uses newly created user accounts. This is not a secret-rotation or history-purge operation.
