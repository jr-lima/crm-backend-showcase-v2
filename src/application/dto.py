"""Data Transfer Objects"""
from pydantic import BaseModel, EmailStr, Field
from typing import Optional, List
from datetime import datetime
from uuid import UUID


class OrganizationCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    slug: str = Field(..., min_length=1, max_length=50, pattern=r"^[a-z0-9-]+$")


class OrganizationResponse(BaseModel):
    id: UUID
    name: str
    slug: str
    is_active: bool
    created_at: datetime

    class Config:
        from_attributes = True


class UserCreate(BaseModel):
    email: EmailStr
    password: str = Field(..., min_length=8)
    full_name: str = Field(..., min_length=1, max_length=100)
    role: str = Field(default="agent", pattern=r"^(admin|manager|agent)$")


class UserResponse(BaseModel):
    id: UUID
    email: EmailStr
    full_name: str
    role: str
    is_active: bool
    created_at: datetime

    class Config:
        from_attributes = True


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"
    expires_in: int


class ContactCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=200)
    phone: str = Field(..., min_length=10, max_length=20)
    email: Optional[EmailStr] = None
    source: str = Field(default="manual", max_length=50)
    tags: List[str] = Field(default_factory=list)
    metadata: dict = Field(default_factory=dict)


class ContactUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=1, max_length=200)
    phone: Optional[str] = Field(None, min_length=10, max_length=20)
    email: Optional[EmailStr] = None
    status: Optional[str] = Field(None, pattern=r"^(new|contacted|qualified|converted|lost)$")
    assigned_to: Optional[UUID] = None
    tags: Optional[List[str]] = None
    metadata: Optional[dict] = None


class ContactResponse(BaseModel):
    id: UUID
    organization_id: UUID
    name: str
    phone: str
    email: Optional[str]
    source: str
    status: str
    assigned_to: Optional[UUID]
    tags: List[str]
    metadata: dict
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class DealCreate(BaseModel):
    contact_id: UUID
    title: str = Field(..., min_length=1, max_length=200)
    value: float = Field(..., ge=0)
    stage: str = Field(default="prospecting", pattern=r"^(prospecting|qualification|proposal|negotiation|closed_won|closed_lost)$")
    probability: int = Field(default=10, ge=0, le=100)
    expected_close_date: Optional[datetime] = None
    assigned_to: Optional[UUID] = None
    metadata: dict = Field(default_factory=dict)


class DealUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=1, max_length=200)
    value: Optional[float] = Field(None, ge=0)
    stage: Optional[str] = Field(None, pattern=r"^(prospecting|qualification|proposal|negotiation|closed_won|closed_lost)$")
    probability: Optional[int] = Field(None, ge=0, le=100)
    expected_close_date: Optional[datetime] = None
    assigned_to: Optional[UUID] = None
    metadata: Optional[dict] = None


class DealResponse(BaseModel):
    id: UUID
    organization_id: UUID
    contact_id: UUID
    title: str
    value: float
    stage: str
    probability: int
    expected_close_date: Optional[datetime]
    assigned_to: Optional[UUID]
    metadata: dict
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class WhatsAppWebhook(BaseModel):
    instance: str
    event: str
    data: dict
    destination: Optional[str] = None
    server_url: Optional[str] = None
    apikey: Optional[str] = None
