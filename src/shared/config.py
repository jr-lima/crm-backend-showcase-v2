"""Application configuration"""
from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import List


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=True,
        extra="ignore",
    )

    # Environment
    ENVIRONMENT: str = "development"
    
    # Database
    DATABASE_URL: str
    POSTGRES_USER: str = "postgres"
    POSTGRES_PASSWORD: str
    POSTGRES_DB: str = "crm"
    SUPABASE_URL: str = ""
    SUPABASE_ANON_KEY: str = ""
    SUPABASE_SERVICE_ROLE_KEY: str = ""
    SUPABASE_BUCKET: str = "whatsapp-media"

    # Redis
    REDIS_URL: str = "redis://localhost:6379"
    REDIS_PASSWORD: str = ""

    # Auth
    SECRET_KEY: str
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60

    # CORS
    CORS_ORIGINS: List[str] = ["http://localhost:3000", "http://localhost:8080"]

    # MRV Integration
    MRV_BASE_URL: str = ""
    MRV_USERNAME: str = ""
    MRV_PASSWORD: str = ""
    MRV_CLIENT_ID: str = ""
    MRV_CLIENT_SECRET: str = ""

    # Evolution API (WhatsApp)
    EVOLUTION_API_URL: str = "http://localhost:8080"
    EVOLUTION_API_KEY: str = ""
    EVOLUTION_INSTANCE_NAME: str = "crm-imobiliario"

    # Salesforce
    SALESFORCE_USER: str = ""
    SALESFORCE_PASSWORD: str = ""
    SALESFORCE_URL: str = ""
    SALESFORCE_LOGIN_TIMEOUT: int = 30000
    SALESFORCE_SECURITY_TOKEN: str = ""

    # Gmail
    GMAIL_USER: str = ""
    GMAIL_APP_PASSWORD: str = ""
    GMAIL_SEARCH_DAYS: int = 1

    # Google
    GOOGLE_SHEET_ID: str = ""
    GOOGLE_API_KEY: str = ""
    GOOGLE_CREDENTIALS_PATH: str = "./credentials.json"

    # Telegram
    TELEGRAM_BOT_TOKEN: str = ""
    TELEGRAM_CHAT_ID: str = ""

    # LLM Providers
    OPENROUTER_API_KEY: str = ""
    OPENROUTER_MODEL: str = "anthropic/claude-3.5-sonnet"
    ANTHROPIC_API_KEY: str = ""
    OLLAMA_URL: str = "http://localhost:11434"
    OLLAMA_MODEL: str = "qwen2.5:7b"
    OLLAMA_EMBED_URL: str = "http://localhost:11434/api/embeddings"
    GROQ_API_KEY: str = ""
    GROQ_MODEL: str = "llama-3.1-70b-versatile"
    NVIDIA_API_KEY: str = ""
    HUGGINGFACE_API_KEY: str = ""
    PERPLEXITY_API_KEY: str = ""

    # Payment Gateways
    MERCADO_PAGO_ACCESS_TOKEN: str = ""
    MERCADO_PAGO_PUBLIC_KEY: str = ""
    MERCADO_PAGO_WEBHOOK_SECRET: str = ""
    STRIPE_PUBLISHABLE_KEY: str = ""
    STRIPE_SECRET_KEY: str = ""

    # Observability
    GRAFANA_PASSWORD: str = "admin"
    GRAFANA_SECRET_KEY: str = ""
    PROMETHEUS_RETENTION: str = "30d"
    LOKI_RETENTION: str = "30d"

    # Email
    SMTP_HOST: str = "smtp.gmail.com"
    SMTP_PORT: int = 587
    SMTP_USER: str = ""
    SMTP_PASSWORD: str = ""
    ALERT_EMAIL: str = ""
    SLACK_WEBHOOK_URL: str = ""

    # Certbot/SSL
    CERTBOT_EMAIL: str = ""
    DOMAINS: str = ""

    # Docker Registry
    REGISTRY: str = "ghcr.io"
    REGISTRY_USER: str = ""
    REGISTRY_TOKEN: str = ""


@lru_cache
def get_settings() -> Settings:
    return Settings()
