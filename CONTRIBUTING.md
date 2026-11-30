# Contributing

Thanks for helping with Tollbooth. Contributions are made under the [MIT license](LICENSE).

## Setup

You need Python 3.12 with [uv](https://docs.astral.sh/uv/), and Node 26 for the dashboard.

```bash
cd backend && uv sync
```

```bash
cd dashboard && npm install
```

The README's [Development](README.md#development) section shows how to run both locally.

## Checks

CI runs these on every pull request, then builds the Docker image and smoke-tests it.

In `backend/`:

```bash
uv run ruff check && uv run ruff format --check && uv run pytest
```

In `dashboard/`:

```bash
npm run lint && npm run format:check && npm run typecheck && npm test && npm run build
```

`uv run ruff format` and `npm run format` fix formatting.

Tests use in-process fakes of the provider APIs, so they need no network access or real API keys. Keep it that way. They run on SQLite by default; CI also runs them on Postgres. To do the same, with a user that has `CREATEDB`:

```bash
TOLLBOOTH_TEST_POSTGRES_URL=postgresql+asyncpg://user@localhost:5432/postgres uv run pytest
```

## Rules every change must keep

- **No prompt or response content is ever stored or logged**, including in error messages. Providers sometimes echo input in errors. `test_no_prompt_or_response_content_is_persisted` checks this.
- **Money is never a float.** Use `Decimal` in code and integer nanodollars (1e-9 USD) in storage.
- **Secrets stay secret.** Virtual keys are stored only as hashes. Provider keys are encrypted at rest and never returned by the API or logged.
- **Storage goes through the repository protocols** in `backend/src/tollbooth/repositories/base.py`, and must work on both SQLite and Postgres.

## Database changes

Edit `backend/src/tollbooth/db.py`, then generate a migration from `backend/`. Use the next number in `src/tollbooth/migrations/versions/` as the revision id.

```bash
mkdir -p data && uv run alembic upgrade head && uv run alembic revision --autogenerate --rev-id 0007 -m "short description"
```

The command uses the local database at `backend/data/tollbooth.db`. Review the generated file: migrations use plain SQLAlchemy types and don't import from `tollbooth`. `test_migrations_match_metadata` fails if the schema and migrations drift apart.

## Pull requests

Work on a branch, open a pull request into `main`, and make sure CI passes.
