# Pakistan Weather Data Pipeline

A scheduled data pipeline that ingests hourly weather forecasts and archive
data for eight Pakistani cities, stores them in PostgreSQL, and answers one
question:

> Which Pakistani cities are facing unusual heat or rain compared with their
> own recent baseline, and how is their forecast changing over time?

**Status: building.** Session 1 (repo skeleton, local database setup, city
seed data) is done. Ingestion, transforms, quality checks, anomaly
detection, and the dashboard are being built in the sessions listed below.
Nothing in this README claims results that do not exist yet.

## Cities

Karachi, Lahore, Islamabad, Faisalabad, Multan, Peshawar, Quetta, Sukkur.
Seed data with coordinates lives in `data/cities.csv`.

## Planned architecture

```text
Open-Meteo Forecast API ─┐
                         ├─> Python ingestion ─> raw payloads + landing tables
Open-Meteo Archive API ──┘                              │
                                                        v
                              PostgreSQL: raw -> core -> mart schemas
                                                        │
                          SQL analytics (rolling baselines, streaks, ranks)
                                                        │
                     anomaly detection + baseline temperature model
                                                        │
                                        dashboard (Power BI)
```

- Forecast ingestion every 6 hours via GitHub Actions; each fetch kept as
  its own snapshot so forecast revisions can be measured.
- Archive backfill for baselines; idempotent upserts so re-runs never
  duplicate rows.
- Data-quality checks (completeness, duplicates, ranges, freshness) run in
  CI and after ingestion, failing loudly instead of silently.

## Build sessions

1. ✅ Repo skeleton, Docker Compose PostgreSQL, city seed data
2. Forecast ingestion script (fetch, save raw JSON, parse, log)
3. Schema SQL: raw/core tables, keys, constraints, idempotent load
4. Archive backfill (90 days) and daily aggregate mart
5. SQL analytics: rolling baselines, heat streaks, rain totals, rankings
6. Data-quality checks, pytest, CI workflow
7. Anomaly detection and baseline temperature model with honest evaluation
8. Dashboard, GitHub Actions schedule, screenshots, trade-offs write-up

## Local setup

Requires Docker and Python 3.12+.

```bash
cp .env.example .env
docker compose up -d
pip install -r requirements.txt
pytest
```

The database defaults in `.env.example` are for local development only.

## Data source and attribution

Weather data by [Open-Meteo](https://open-meteo.com/), used under the
CC-BY 4.0 licence for non-commercial purposes. Forecast and archive values
are weather-model output, not station observations.
