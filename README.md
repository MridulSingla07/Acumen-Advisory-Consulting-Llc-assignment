# Acumen Advisory Consulting Llc Backend Assessment

A data pipeline with 3 Docker services: Flask mock-server, FastAPI pipeline-service, and PostgreSQL.

## Prerequisites

- Docker Desktop (running)

## Setup

```bash
docker-compose up -d
```

## Testing

**Flask Mock Server (port 5000)**

```bash
# Health check
curl http://localhost:5000/api/health

# GET customer list with pagination
curl "http://localhost:5000/api/customers?page=1&limit=5"

# GET customer by ID
curl http://localhost:5000/api/customers/C001

**FastAPI Pipeline Service (port 8000)**

```bash
# Ingest data from Flask into PostgreSQL
curl -X POST http://localhost:8000/api/ingest

# GET customer list from database with pagination
curl "http://localhost:8000/api/customers?page=1&limit=5"

# GET customer by ID from database
curl http://localhost:8000/api/customers/C001

## Stop

```bash
docker-compose down
```
