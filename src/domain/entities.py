"""Domain entities"""
from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional
from uuid import UUID, uuid4


@dataclass
class Organization:
    """Multi-tenant organization"""
    id: UUID = field(default_factory=uuid4)
    name: str = ""
    slug: str = ""
    is_active: bool = True
    created_at: datetime = field(default_factory=datetime.utcnow)
    updated_at: datetime = field(default_factory=datetime.utcnow)


@dataclass
class User:
    """System user"""
    id: UUID = field(default_factory=uuid4)
    organization_id: UUID
    email: str = ""
    hashed_password: str = ""
    full_name: str = ""
    role: str = "agent"
    is_active: bool = True
    created_at: datetime = field(default_factory=datetime.utcnow)
    updated_at: datetime = field(default_factory=datetime.utcnow)


@dataclass
class Contact:
    """Lead/Contact in CRM"""
    id: UUID = field(default_factory=uuid4)
    organization_id: UUID
    name: str = ""
    phone: str = ""
    email: str = ""
    source: str = ""
    status: str = "new"
    assigned_to: Optional[UUID] = None
    tags: list = field(default_factory=list)
    metadata: dict = field(default_factory=dict)
    created_at: datetime = field(default_factory=datetime.utcnow)
    updated_at: datetime = field(default_factory=datetime.utcnow)


@dataclass
class Deal:
    """Sales opportunity"""
    id: UUID = field(default_factory=uuid4)
    organization_id: UUID
    contact_id: UUID
    title: str = ""
    value: float = 0.0
    stage: str = "prospecting"
    probability: int = 10
    expected_close_date: Optional[datetime] = None
    assigned_to: Optional[UUID] = None
    metadata: dict = field(default_factory=dict)
    created_at: datetime = field(default_factory=datetime.utcnow)
    updated_at: datetime = field(default_factory=datetime.utcnow)


@dataclass
class WhatsAppMessage:
    """WhatsApp message record"""
    id: UUID = field(default_factory=uuid4)
    organization_id: UUID
    contact_id: Optional[UUID] = None
    message_id: str = ""
    from_number: str = ""
    to_number: str = ""
    body: str = ""
    media_url: Optional[str] = None
    direction: str = "inbound"
    status: str = "received"
    timestamp: datetime = field(default_factory=datetime.utcnow)
