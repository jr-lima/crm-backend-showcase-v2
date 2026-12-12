# CRM Imobiliário Backend Showcase

> **Sanitized portfolio version** — Real credentials, internal IPs, and production secrets removed.

## Visão Geral

Backend multi-tenant para CRM imobiliário com integração WhatsApp Business:
- **Clean Architecture** (Domain-Driven Design)
- **FastAPI** + SQLAlchemy 2.0 (async) + PostgreSQL
- **Multi-tenant** com isolamento de dados por organização
- **Event-driven** com domain events
- **Observabilidade** completa (OpenTelemetry, Prometheus, Grafana, Loki)

## Métricas de Produção (Sanitizadas)

| Métrica | Valor |
|---------|-------|
| Organizações ativas | 12+ |
| Usuários ativos | 200+ |
| Mensagens WhatsApp/mês | 50.000+ |
| Uptime API | 99.95% |

## Stack Tecnológica

| Camada | Tecnologia |
|--------|------------|
| **Language** | Python 3.12 |
| **Framework** | FastAPI 0.111+ |
| **ORM** | SQLAlchemy 2.0 (async) + asyncpg |
| **Migrations** | Alembic |
| **Validation** | Pydantic 2 |
| **Database** | PostgreSQL 16 |
| **Cache/Queue** | Redis 7 |
| **WhatsApp** | Evolution API (self-hosted) |
| **Auth** | JWT (python-jose) + bcrypt |
| **Observabilidade** | OpenTelemetry, Prometheus, Grafana, Loki |
| **Deploy** | Docker Compose, Nginx, Certbot |

## Arquitetura

```
src/
├── domain/           # Pure business logic (entities, events, repository interfaces)
├── application/      # Use cases, services, DTOs, ports
├── infrastructure/   # Adapters: Postgres, Redis, WhatsApp, Salesforce, Email
├── interfaces/       # HTTP (FastAPI), CLI, WebSocket
└── shared/           # Kernel: config, exceptions, base classes
```

### Princípios

- **Dependency Rule:** domain → application → infrastructure → interfaces
- **Imports absolutos** a partir de `src.` (`from src.domain...`)
- **Erros:** Domain exceptions → App handles → HTTP middleware mapeia status codes
- **Testes:** Unit (domain/app, sem IO) > Integration (infra, DB real) > E2E (API)

## Estrutura do Projeto

```
crm-backend-showcase/
├── src/
│   ├── domain/              # Entities, value objects, domain events, repository interfaces
│   ├── application/         # Use cases, services, DTOs, ports
│   ├── infrastructure/      # Database, Redis, WhatsApp, Email, Salesforce adapters
│   ├── interfaces/          # FastAPI routes, WebSocket, CLI
│   ├── shared/              # Config, exceptions, base classes
│   ├── main.py              # FastAPI app factory
│   ├── alembic/             # Database migrations
│   ├── pyproject.toml       # Project config
│   ├── requirements.txt     # Python dependencies
│   ├── .env.example         # Environment template
│   ├── Dockerfile           # Multi-stage build
│   ├── docker-compose.yml   # Local development stack
│   └── Makefile             # Common commands
├── deploy/                  # Production deployment configs
├── docs/                    # Architecture, ADRs, runbooks
├── tests/                   # Unit, integration, E2E tests
└── README.md
```

## Configuração Local

```bash
# Clone
git clone https://github.com/jr-lima/crm-backend-showcase-v2.git
cd crm-backend-showcase-v2

# Environment
cp src/.env.example src/.env
# Edite src/.env com seus valores

# Start stack (Postgres, Redis, Evolution API)
make -C src up

# Run migrations
make -C src migrate

# Start dev server
make -C src dev
```

## Variáveis de Ambiente

Veja `src/.env.example` para template completo:

- **Database:** `DATABASE_URL`, `POSTGRES_*`, `SUPABASE_*` (opcional)
- **Redis:** `REDIS_URL`, `REDIS_PASSWORD`
- **Auth:** `SECRET_KEY`, `ALGORITHM`, `ACCESS_TOKEN_EXPIRE_MINUTES`
- **WhatsApp:** `EVOLUTION_API_URL`, `EVOLUTION_API_KEY`, `EVOLUTION_INSTANCE_NAME`
- **LLM:** `OPENROUTER_API_KEY`, `ANTHROPIC_API_KEY`, `OLLAMA_URL`
- **Email:** `SMTP_HOST`, `SMTP_PORT`, `SMTP_USER`, `SMTP_PASSWORD`
- **Observability:** `GRAFANA_PASSWORD`, `PROMETHEUS_RETENTION`, `LOKI_RETENTION`

## Principais Endpoints (Exemplos)

| Método | Endpoint | Descrição |
|--------|----------|-----------|
| `POST` | `/api/v1/auth/login` | Login JWT |
| `POST` | `/api/v1/contacts` | Criar lead/contato |
| `GET` | `/api/v1/contacts` | Listar com filtros/paginação |
| `POST` | `/api/v1/deals` | Criar oportunidade |
| `PUT` | `/api/v1/deals/{id}` | Atualizar oportunidade |
| `POST` | `/api/v1/whatsapp/webhook` | Evolution API webhook |
| `GET` | `/health` | Health check |
| `GET` | `/metrics` | Prometheus metrics |

## Testes

```bash
# Unit tests
make -C src test

# Com coverage
make -C src test-cov

# Linting
make -C src lint

# Type checking
make -C src typecheck
```

## Deploy

```bash
# Build images
make -C src build

# Deploy to VPS (blue/green)
make -C src deploy-blue
# ou
make -C src deploy-green
```

## Segurança

Este repositório é uma **versão sanitizada** para portfólio:
- ❌ Nenhum IP real de servidores (VPS, Oracle Cloud)
- ❌ Nenhuma credencial real (Salesforce, Gmail, WhatsApp, LLM providers)
- ❌ Nenhum token real (Stripe, Mercado Pago, Supabase, GitHub)
- ❌ Nenhuma chave privada (Oracle, SSH, Certbot)
- ❌ Nenhum dado de clientes/imóveis reais
- ✅ Apenas estrutura, padrões arquiteturais e código de exemplo

**Original:** Repositório privado `jr-lima/crm-backend` (produção)

---

*Parte do portfólio de José Costa de Lima Jr — [github.com/jr-lima](https://github.com/jr-lima)*
