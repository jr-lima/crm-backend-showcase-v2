"""Application services (Use Cases)"""
from typing import Optional, List
from uuid import UUID
from src.domain.entities import Organization, User, Contact, Deal, WhatsAppMessage
from src.domain.repositories import (
    OrganizationRepository, UserRepository, ContactRepository, DealRepository, WhatsAppMessageRepository
)
from src.domain.events import LeadCreated, DealCreated, DealUpdated, MessageReceived, MessageSent
from src.shared.exceptions import EntityNotFound, ValidationError, BusinessRuleViolation
from src.application.dto import (
    OrganizationCreate, ContactCreate, ContactUpdate, DealCreate, DealUpdate, WhatsAppWebhook
)


class OrganizationService:
    def __init__(self, repo: OrganizationRepository):
        self.repo = repo

    async def create(self, data: OrganizationCreate) -> Organization:
        existing = await self.repo.get_by_slug(data.slug)
        if existing:
            raise ValidationError(f"Organization with slug '{data.slug}' already exists")
        
        org = Organization(name=data.name, slug=data.slug)
        return await self.repo.create(org)

    async def get_by_id(self, org_id: UUID) -> Organization:
        org = await self.repo.get_by_id(org_id)
        if not org:
            raise EntityNotFound("Organization", str(org_id))
        return org


class ContactService:
    def __init__(
        self, 
        repo: ContactRepository,
        event_bus = None
    ):
        self.repo = repo
        self.event_bus = event_bus

    async def create(self, org_id: UUID, data: ContactCreate) -> Contact:
        existing = await self.repo.get_by_phone(org_id, data.phone)
        if existing:
            raise ValidationError(f"Contact with phone {data.phone} already exists in this organization")
        
        contact = Contact(
            organization_id=org_id,
            name=data.name,
            phone=data.phone,
            email=data.email,
            source=data.source,
            tags=data.tags,
            metadata=data.metadata,
        )
        created = await self.repo.create(contact)
        
        if self.event_bus:
            await self.event_bus.publish(LeadCreated(contact.id, org_id))
        
        return created

    async def get_by_id(self, contact_id: UUID) -> Contact:
        contact = await self.repo.get_by_id(contact_id)
        if not contact:
            raise EntityNotFound("Contact", str(contact_id))
        return contact

    async def list(
        self, org_id: UUID, status: Optional[str] = None, limit: int = 50, offset: int = 0
    ) -> List[Contact]:
        return await self.repo.list_by_organization(org_id, status, limit, offset)

    async def update(self, contact_id: UUID, data: ContactUpdate) -> Contact:
        contact = await self.get_by_id(contact_id)
        
        if data.name is not None:
            contact.name = data.name
        if data.phone is not None:
            existing = await self.repo.get_by_phone(contact.organization_id, data.phone)
            if existing and existing.id != contact_id:
                raise ValidationError(f"Contact with phone {data.phone} already exists")
            contact.phone = data.phone
        if data.email is not None:
            contact.email = data.email
        if data.status is not None:
            contact.status = data.status
        if data.assigned_to is not None:
            contact.assigned_to = data.assigned_to
        if data.tags is not None:
            contact.tags = data.tags
        if data.metadata is not None:
            contact.metadata = data.metadata
        
        return await self.repo.update(contact)


class DealService:
    def __init__(
        self,
        repo: DealRepository,
        contact_repo: ContactRepository,
        event_bus = None
    ):
        self.repo = repo
        self.contact_repo = contact_repo
        self.event_bus = event_bus

    async def create(self, org_id: UUID, data: DealCreate) -> Deal:
        contact = await self.contact_repo.get_by_id(data.contact_id)
        if not contact or contact.organization_id != org_id:
            raise EntityNotFound("Contact", str(data.contact_id))
        
        deal = Deal(
            organization_id=org_id,
            contact_id=data.contact_id,
            title=data.title,
            value=data.value,
            stage=data.stage,
            probability=data.probability,
            expected_close_date=data.expected_close_date,
            assigned_to=data.assigned_to,
            metadata=data.metadata,
        )
        created = await self.repo.create(deal)
        
        if self.event_bus:
            await self.event_bus.publish(DealCreated(deal.id, org_id))
        
        return created

    async def get_by_id(self, deal_id: UUID) -> Deal:
        deal = await self.repo.get_by_id(deal_id)
        if not deal:
            raise EntityNotFound("Deal", str(deal_id))
        return deal

    async def list(
        self, org_id: UUID, stage: Optional[str] = None, limit: int = 50, offset: int = 0
    ) -> List[Deal]:
        return await self.repo.list_by_organization(org_id, stage, limit, offset)

    async def update(self, deal_id: UUID, data: DealUpdate) -> Deal:
        deal = await self.get_by_id(deal_id)
        changes = {}
        
        if data.title is not None:
            changes["title"] = data.title
            deal.title = data.title
        if data.value is not None:
            changes["value"] = data.value
            deal.value = data.value
        if data.stage is not None:
            changes["stage"] = data.stage
            deal.stage = data.stage
        if data.probability is not None:
            changes["probability"] = data.probability
            deal.probability = data.probability
        if data.expected_close_date is not None:
            changes["expected_close_date"] = data.expected_close_date
            deal.expected_close_date = data.expected_close_date
        if data.assigned_to is not None:
            changes["assigned_to"] = str(data.assigned_to)
            deal.assigned_to = data.assigned_to
        if data.metadata is not None:
            changes["metadata"] = data.metadata
            deal.metadata = data.metadata
        
        updated = await self.repo.update(deal)
        
        if self.event_bus and changes:
            await self.event_bus.publish(DealUpdated(deal.id, deal.organization_id, changes))
        
        return updated


class WhatsAppService:
    def __init__(
        self,
        msg_repo: WhatsAppMessageRepository,
        contact_repo: ContactRepository,
        contact_service: ContactService,
        event_bus = None
    ):
        self.msg_repo = msg_repo
        self.contact_repo = contact_repo
        self.contact_service = contact_service
        self.event_bus = event_bus

    async def process_webhook(self, org_id: UUID, webhook: WhatsAppWebhook) -> dict:
        if webhook.event != "messages.upsert":
            return {"status": "ignored", "event": webhook.event}
        
        data = webhook.data
        message_data = data.get("messages", [{}])[0]
        
        from_number = message_data.get("key", {}).get("remoteJid", "").replace("@s.whatsapp.net", "")
        body = message_data.get("message", {}).get("conversation", "") or \
               message_data.get("message", {}).get("extendedTextMessage", {}).get("text", "")
        message_id = message_data.get("key", {}).get("id", "")
        
        if not from_number or not message_id:
            return {"status": "error", "reason": "Invalid webhook data"}
        
        contact = await self.contact_repo.get_by_phone(org_id, from_number)
        if not contact:
            contact = await self.contact_service.create(org_id, ContactCreate(
                name=f"WhatsApp {from_number}",
                phone=from_number,
                source="whatsapp",
            ))
        
        msg = WhatsAppMessage(
            organization_id=org_id,
            contact_id=contact.id,
            message_id=message_id,
            from_number=from_number,
            to_number=data.get("destination", ""),
            body=body,
            direction="inbound",
            status="received",
        )
        await self.msg_repo.create(msg)
        
        if self.event_bus:
            await self.event_bus.publish(MessageReceived(msg.id, org_id))
        
        return {"status": "ok", "contact_id": str(contact.id), "message_id": str(msg.id)}
