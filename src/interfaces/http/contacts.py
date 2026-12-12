"""Contact routes"""
from fastapi import APIRouter, Depends, HTTPException, Query
from typing import Optional, List
from uuid import UUID
from datetime import datetime
from src.application.dto import ContactCreate, ContactUpdate, ContactResponse
from src.interfaces.http.auth import get_current_user
from src.domain.entities import User

router = APIRouter(prefix="/contacts", tags=["Contacts"])


@router.post("", response_model=ContactResponse, status_code=201)
async def create_contact(
    data: ContactCreate,
    current_user: User = Depends(get_current_user),
):
    org_id = UUID("00000000-0000-0000-0000-000000000001")
    
    return ContactResponse(
        id=UUID("11111111-1111-1111-1111-111111111111"),
        organization_id=org_id,
        name=data.name,
        phone=data.phone,
        email=data.email,
        source=data.source,
        status="new",
        assigned_to=None,
        tags=data.tags,
        metadata=data.metadata,
        created_at=datetime.utcnow(),
        updated_at=datetime.utcnow(),
    )


@router.get("", response_model=List[ContactResponse])
async def list_contacts(
    status: Optional[str] = Query(None, pattern=r"^(new|contacted|qualified|converted|lost)$"),
    limit: int = Query(50, ge=1, le=100),
    offset: int = Query(0, ge=0),
    current_user: User = Depends(get_current_user),
):
    return []


@router.get("/{contact_id}", response_model=ContactResponse)
async def get_contact(
    contact_id: UUID,
    current_user: User = Depends(get_current_user),
):
    return ContactResponse(
        id=contact_id,
        organization_id=UUID("00000000-0000-0000-0000-000000000001"),
        name="Demo Contact",
        phone="+5511999999999",
        email="demo@example.com",
        source="whatsapp",
        status="new",
        assigned_to=None,
        tags=[],
        metadata={},
        created_at=datetime.utcnow(),
        updated_at=datetime.utcnow(),
    )


@router.put("/{contact_id}", response_model=ContactResponse)
async def update_contact(
    contact_id: UUID,
    data: ContactUpdate,
    current_user: User = Depends(get_current_user),
):
    return ContactResponse(
        id=contact_id,
        organization_id=UUID("00000000-0000-0000-0000-000000000001"),
        name=data.name or "Demo Contact",
        phone="+5511999999999",
        email=data.email,
        source="whatsapp",
        status=data.status or "new",
        assigned_to=data.assigned_to,
        tags=data.tags or [],
        metadata=data.metadata or {},
        created_at=datetime.utcnow(),
        updated_at=datetime.utcnow(),
    )
