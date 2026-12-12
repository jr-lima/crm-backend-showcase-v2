"""Deal routes"""
from fastapi import APIRouter, Depends, HTTPException, Query
from typing import Optional, List
from uuid import UUID
from datetime import datetime
from src.application.dto import DealCreate, DealUpdate, DealResponse
from src.interfaces.http.auth import get_current_user
from src.domain.entities import User

router = APIRouter(prefix="/deals", tags=["Deals"])


@router.post("", response_model=DealResponse, status_code=201)
async def create_deal(
    data: DealCreate,
    current_user: User = Depends(get_current_user),
):
    org_id = UUID("00000000-0000-0000-0000-000000000001")
    
    return DealResponse(
        id=UUID("22222222-2222-2222-2222-222222222222"),
        organization_id=org_id,
        contact_id=data.contact_id,
        title=data.title,
        value=data.value,
        stage=data.stage,
        probability=data.probability,
        expected_close_date=data.expected_close_date,
        assigned_to=data.assigned_to,
        metadata=data.metadata,
        created_at=datetime.utcnow(),
        updated_at=datetime.utcnow(),
    )


@router.get("", response_model=List[DealResponse])
async def list_deals(
    stage: Optional[str] = Query(None, pattern=r"^(prospecting|qualification|proposal|negotiation|closed_won|closed_lost)$"),
    limit: int = Query(50, ge=1, le=100),
    offset: int = Query(0, ge=0),
    current_user: User = Depends(get_current_user),
):
    return []


@router.get("/{deal_id}", response_model=DealResponse)
async def get_deal(
    deal_id: UUID,
    current_user: User = Depends(get_current_user),
):
    return DealResponse(
        id=deal_id,
        organization_id=UUID("00000000-0000-0000-0000-000000000001"),
        contact_id=UUID("11111111-1111-1111-1111-111111111111"),
        title="Demo Deal",
        value=100000.0,
        stage="prospecting",
        probability=10,
        expected_close_date=None,
        assigned_to=None,
        metadata={},
        created_at=datetime.utcnow(),
        updated_at=datetime.utcnow(),
    )


@router.put("/{deal_id}", response_model=DealResponse)
async def update_deal(
    deal_id: UUID,
    data: DealUpdate,
    current_user: User = Depends(get_current_user),
):
    return DealResponse(
        id=deal_id,
        organization_id=UUID("00000000-0000-0000-0000-000000000001"),
        contact_id=UUID("11111111-1111-1111-1111-111111111111"),
        title=data.title or "Demo Deal",
        value=data.value or 100000.0,
        stage=data.stage or "prospecting",
        probability=data.probability or 10,
        expected_close_date=data.expected_close_date,
        assigned_to=data.assigned_to,
        metadata=data.metadata or {},
        created_at=datetime.utcnow(),
        updated_at=datetime.utcnow(),
    )
