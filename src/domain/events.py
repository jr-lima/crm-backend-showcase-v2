"""Domain events"""
from dataclasses import dataclass, field
from datetime import datetime
from typing import Any, Dict, Optional
from uuid import UUID, uuid4


@dataclass
class DomainEvent:
    """Base domain event"""
    event_id: UUID = field(default_factory=uuid4)
    event_type: str = ""
    aggregate_id: UUID = field(default_factory=uuid4)
    occurred_at: datetime = field(default_factory=datetime.utcnow)
    payload: Dict[str, Any] = field(default_factory=dict)
    metadata: Dict[str, Any] = field(default_factory=dict)


@dataclass
class LeadCreated(DomainEvent):
    def __init__(self, contact_id: UUID, organization_id: UUID, **payload):
        super().__init__(
            event_type="LeadCreated",
            aggregate_id=contact_id,
            payload={"contact_id": str(contact_id), "organization_id": str(organization_id), **payload}
        )


@dataclass
class DealCreated(DomainEvent):
    def __init__(self, deal_id: UUID, organization_id: UUID, **payload):
        super().__init__(
            event_type="DealCreated",
            aggregate_id=deal_id,
            payload={"deal_id": str(deal_id), "organization_id": str(organization_id), **payload}
        )


@dataclass
class DealUpdated(DomainEvent):
    def __init__(self, deal_id: UUID, organization_id: UUID, changes: Dict[str, Any], **payload):
        super().__init__(
            event_type="DealUpdated",
            aggregate_id=deal_id,
            payload={"deal_id": str(deal_id), "organization_id": str(organization_id), "changes": changes, **payload}
        )


@dataclass
class MessageReceived(DomainEvent):
    def __init__(self, message_id: UUID, organization_id: UUID, **payload):
        super().__init__(
            event_type="MessageReceived",
            aggregate_id=message_id,
            payload={"message_id": str(message_id), "organization_id": str(organization_id), **payload}
        )


@dataclass
class MessageSent(DomainEvent):
    def __init__(self, message_id: UUID, organization_id: UUID, **payload):
        super().__init__(
            event_type="MessageSent",
            aggregate_id=message_id,
            payload={"message_id": str(message_id), "organization_id": str(organization_id), **payload}
        )
