param()
Write-Host "Starting Postgres+Redis via docker-compose..."
docker-compose up -d db redis

Start-Sleep -Seconds 5

Write-Host "Running Alembic migrations inside api service container..."
# use the container's shell (the image is Linux-based and does not include PowerShell)
docker-compose run --rm api sh -c "alembic -c alembic.ini upgrade head"

Write-Host "Migrations applied."
