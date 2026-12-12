"""WhatsApp webhook routes"""
from fastapi import APIRouter, Depends, HTTPException, Header
from src.application.dto import WhatsAppWebhook
from src.shared.config import get_settings
from uuid import UUID

router = APIRouter(prefix="/whatsapp", tags=["WhatsApp"])


@router.post("/webhook")
async def whatsapp_webhook(
    webhook: WhatsAppWebhook,
    x_apikey: str = Header(None),
):
    settings = get_settings()
    
    if x_apikey != settings.EVOLUTION_API_KEY:
        raise HTTPException(status_code=401, detail="Invalid API key")
    
    org_id = UUID("00000000-0000-0000-0000-000000000001")
    
    return {"status": "ok", "event": webhook.event}


@router.get("/status")
async def whatsapp_status():
    return {"status": "connected", "instance": "crm-imobiliario"}
