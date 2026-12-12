# Onboarding Guide

## Prerequisites

- Python 3.12+
- Docker & Docker Compose
- Git
- Make

## Quick Start (5 minutes)

```bash
# 1. Clone
git clone https://github.com/jr-lima/crm-backend-showcase-v2.git
cd crm-backend-showcase-v2

# 2. Configure environment
cp src/.env.example src/.env
# Edit src/.env with your values (at minimum: DATABASE_URL, SECRET_KEY)

# 3. Start services
make -C src up

# 4. Run migrations
make -C src migrate

# 5. Seed demo data
make -C src seed

# 6. Start development server
make -C src dev
```

## API Documentation

Open http://localhost:8000/docs for Swagger UI.

## Running Tests

```bash
# All tests with coverage
make -C src test

# Specific test file
docker-compose exec api pytest src/tests/test_domain.py -v
```

## Code Quality

```bash
# Lint
make -C src lint

# Type check
make -C src typecheck
```

## Project Structure

```
src/
├── domain/           # Pure business logic (no dependencies)
├── application/      # Use cases, DTOs, ports
├── infrastructure/   # Database, external APIs, adapters
├── interfaces/       # HTTP, CLI, WebSocket
├── shared/           # Config, exceptions, base classes
├── main.py           # FastAPI app factory
├── alembic/          # Migrations
├── tests/            # Unit, integration, E2E
├── scripts/          # Utility scripts
├── requirements.txt  # Dependencies
├── pyproject.toml    # Project config
├── .env.example      # Env template
├── Dockerfile        # Multi-stage build
├── docker-compose.yml # Local dev stack
├── Makefile          # Common commands
└── deploy/           # Production configs
```

## Conventions

- **Imports:** Absolute from `src.` (`from src.domain...`)
- **Layers:** domain → application → infrastructure → interfaces
- **Errors:** Domain exceptions → App handles → HTTP middleware
- **Testing:** Unit > Integration > E2E
- **Naming:** snake_case files/functions, PascalCase classes
- **Commits:** Conventional Commits (feat:, fix:, docs:, etc.)
