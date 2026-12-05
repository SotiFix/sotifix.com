# SotiFix Studio

HTML/CSS/JavaScript frontend + Django 5.2 LTS backend, SQLite, Django admin.

## Offline preview
Open index.html from the extracted repository. Account, community and tickets require the backend. Do not expose the repository using a generic static server in production.

## Docker (local development)
1. Copy .env.example to .env. Generate a unique secret: `python -c "import secrets; print(secrets.token_urlsafe(64))"` and set DJANGO_SECRET_KEY.
2. Run `docker compose up -d --build`.
3. Run `docker compose exec web python manage.py createsuperuser` to create the administrator.
4. Open http://localhost:8000/ and http://localhost:8000/admin/.
5. Set DJANGO_REGISTRATION_OPEN=1 only for controlled testing if needed; restart/recreate the container after config changes.

## Development without Docker
Install requirements in a virtualenv, set the environment variables from .env.example in your shell (generate a real secret), run `python manage.py migrate`, `python manage.py createsuperuser`, then `python manage.py runserver`.

## Checks
`python manage.py check`, `python manage.py makemigrations --check --dry-run`, `python manage.py test`, `python tools/check_links.py`. Set a test secret and DJANGO_DEBUG=1 first.

## Production
See [deployment notes](docs/DEPLOYMENT.md). This branch is an MVP, not a production acceptance. Main remains unchanged.
