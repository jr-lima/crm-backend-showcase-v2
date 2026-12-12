# Architecture Documentation

## C4 Context Diagram

```
┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│   Client    │────▶│  CRM API    │────▶│ PostgreSQL  │
│  (Frontend) │     │  (FastAPI)  │     │  (Primary)  │
└─────────────┘     └─────────────┘     └─────────────┘
                           │
                           ▼
                    ┌─────────────┐
                    │   Redis     │
                    │  (Cache/    │
                    │   Queue)    │
                    └─────────────┘
                           │
                           ▼
                    ┌─────────────┐
                    │ Evolution   │
                    │   API       │
                    │ (WhatsApp)  │
                    └─────────────┘
```

## Data Flow: WhatsApp Webhook

```
Evolution API → POST /api/v1/whatsapp/webhook
                    │
                    ▼
            Validate API Key
                    │
                    ▼
         Find/Create Contact by Phone
                    │
                    ▼
         Save WhatsAppMessage (inbound)
                    │
                    ▼
         Emit MessageReceived Event
                    │
                    ▼
         (Async) Process with LLM
                    │
                    ▼
         Send Response via Evolution API
```

## Security

- JWT authentication (HS256, configurable expiry)
- bcrypt password hashing
- API key validation for webhooks
- CORS policy per environment
- Rate limiting (planned)
- Input validation via Pydantic
- SQL injection prevention via SQLAlchemy ORM
