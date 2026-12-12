.PHONY: help up down migrate seed test lint typecheck build dev logs clean

help:
	@echo "CRM Backend - Available commands:"
	@echo "  make up          - Start all services (Postgres, Redis, Evolution API, API)"
	@echo "  make down        - Stop all services"
	@echo "  make migrate     - Run Alembic migrations"
	@echo "  make seed        - Seed development data"
	@echo "  make test        - Run tests with coverage"
	@echo "  make lint        - Run ruff linter"
	@echo "  make typecheck   - Run mypy type checker"
	@echo "  make build       - Build Docker images"
	@echo "  make dev         - Start API in development mode (requires services running)"
	@echo "  make logs        - Show service logs"
	@echo "  make clean       - Remove containers, volumes, and build artifacts"

up:
	docker-compose up -d --build

down:
	docker-compose down -v

migrate:
	docker-compose exec api alembic upgrade head

seed:
	docker-compose exec api python -m scripts.seed

test:
	docker-compose exec api pytest -v --cov=src --cov-report=term-missing

lint:
	docker-compose exec api ruff check src/

typecheck:
	docker-compose exec api mypy src/

build:
	docker-compose build

dev:
	uvicorn main:app --host 0.0.0.0 --port 8000 --reload

logs:
	docker-compose logs -f

clean:
	docker-compose down -v --rmi all
	rm -rf __pycache__ .pytest_cache .coverage htmlcov dist build *.egg-info
