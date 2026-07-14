#!/usr/bin/env bash
set -euo pipefail

echo "Starting Postgres+Redis via docker-compose..."
docker-compose up -d db redis

echo "Waiting 5s for services to initialize..."
sleep 5

echo "Running Alembic migrations inside api service container..."
docker-compose run --rm api sh -c "alembic -c alembic.ini upgrade head"

echo "Migrations applied."
