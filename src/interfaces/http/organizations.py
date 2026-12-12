"""Organization routes"""
from fastapi import APIRouter, Depends, HTTPException
from uuid import UUID
from datetime import datetime
from src.application.dto import OrganizationCreate, OrganizationResponse
from src.interfaces.http.auth import get_current_user
from src.domain.entities import User

router = APIRouter(prefix="/organizations", tags=["Organizations"])


@router.post("", response_model=OrganizationResponse, status_code=201)
async def create_organization(
    data: OrganizationCreate,
    current_user: User = Depends(get_current_user),
):
    if current_user.role != "admin":
        raise HTTPException(status_code=403, detail="Admin access required")
    
    return OrganizationResponse(
        id=UUID("00000000-0000-0000-0000-000000000001"),
        name=data.name,
        slug=data.slug,
        is_active=True,
        created_at=datetime.utcnow(),
    )


@router.get("/{org_id}", response_model=OrganizationResponse)
async def get_organization(
    org_id: UUID,
    current_user: User = Depends(get_current_user),
):
    return OrganizationResponse(
        id=org_id,
        name="Demo Organization",
        slug="demo",
        is_active=True,
        created_at=datetime.utcnow(),
    )
