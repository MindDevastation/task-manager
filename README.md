# Task Manager

A Django portfolio project for a small internal team: create tasks, define priorities and deadlines, assign workers, and review completion. Staff can create, edit and delete tasks; workers can view and toggle completion only for tasks assigned to them. A worker can view their own profile; staff can view the directory.

This is an educational/portfolio application, not a production-ready multi-tenant SaaS. The hardening branch fixes verified access-control and dashboard defects without replacing the original project or claiming paid-client delivery.

## Local demo

Python 3.12 is the validated runtime. Create an isolated environment and install the pinned packages:

```sh
python -m venv .venv
source .venv/bin/activate  # Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Copy `env.sample` to `.env`, set a long random `SECRET_KEY`, and leave `APP_ENV=development` for a local demo. Generate a key locally with `python -c 'import secrets; print(secrets.token_urlsafe(48))'`; do not share or commit it. Without a configured key, the local-only process generates an ephemeral random value, so sessions do not survive restart.

```sh
python manage.py migrate
python manage.py collectstatic --noinput
python manage.py createsuperuser
python manage.py runserver 127.0.0.1:8000
```

Log in, use `/admin/` to create a non-staff worker, a position and task type, then create a task and assign it to the worker. Confirm the worker sees only their assignments. Do not use real employee or customer data in this demo. The historical fixture with publicly known demo-account credentials has been omitted from this main-review tree. Historical public commits retain it; never import those accounts into a public or production instance. The Docker ignore rule also excludes accidentally copied fixtures.

## Checks

```sh
python manage.py test -v 2
python manage.py makemigrations --check --dry-run
python -m pip check
```

The test suite covers models, authentication, role boundaries, object-level access, dashboard and combined filters, CSRF, staff CRUD, and production environment guardrails. See `PORTFOLIO_AUDIT.md` for dated receipts and remaining limitations.

## Local Docker configuration (candidate)

After setting a strong `SECRET_KEY` in `.env`, run `docker compose up --build`. Open `http://127.0.0.1:5085/`. The compose configuration exposes the service only on loopback and keeps SQLite in a named volume. The image runs as a nonroot user and performs migrations and static collection at runtime; no demo accounts are loaded. Docker is not installed in the audit environment, so this exact image/compose path is not runtime-verified. The old nginx configuration is retained for history but not used by the local compose setup.

## Deployment limits

`APP_ENV=production` requires a strong configured key and explicit hostnames. It disables debug, sets secure cookies and HTTPS redirects. Configure `TRUST_PROXY_SSL_HEADER=true` only when a trusted proxy strips and replaces the forwarded protocol header. Production password-reset email remains disabled by default; configure and test a proper mail backend before deployment. Application signup and legacy admin theme auth paths require additional review. Database backup/restore, managed database credentials, role/group policy, rate limiting, domain-wide HSTS, dependency vulnerability scans and live deployment are not validated here. The Render manifest is a legacy deployment candidate, not an instruction to activate hosting or spend money.

## Screenshots and credits

Historical screenshots (pre-hardening) are preserved in `prev/`. UI starter and assets incorporate AppSeed and Creative Tim's Corporate UI; see the existing `LICENSE.md` for attribution and restrictions. Do not republish the UI theme separately. Rights review is required before commercial redistribution or a public service launch.
