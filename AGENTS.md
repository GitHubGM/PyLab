# KodDapter contributor guide

Use Python 3.12 and Node 22. Start with `cp .env.example .env`, fill in the secrets, then `docker compose up --build -d`. Run `make seed`, `make test`, and `make validate-course`. Use `docker compose logs -f worker runner` to diagnose jobs. Run migrations with `docker compose run --rm api alembic upgrade head`.

Only the runner talks to Docker. Keep student files, container output and claimed results untrusted. The worker owns expected values, hidden cases, scoring and immutable submissions. Never import student code into the backend. Keep all course files under course/ and interface copy in the matching English, Kazakh and Russian catalogs in frontend/src/en.ts, kk.ts and ru.ts. Validate every edited week before extending the curriculum.
