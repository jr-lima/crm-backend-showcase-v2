"""Domain layer tests"""
import pytest
from uuid import UUID, uuid4
from src.domain.entities import Organization, User, Contact, Deal


def test_organization_creation():
    org = Organization(name="Test Org", slug="test-org")
    assert org.name == "Test Org"
    assert org.slug == "test-org"
    assert org.is_active is True
    assert isinstance(org.id, UUID)


def test_user_creation():
    org_id = uuid4()
    user = User(
        organization_id=org_id,
        email="test@example.com",
        hashed_password="hashed",
        full_name="Test User",
        role="agent",
    )
    assert user.organization_id == org_id
    assert user.email == "test@example.com"
    assert user.role == "agent"


def test_contact_creation():
    org_id = uuid4()
    contact = Contact(
        organization_id=org_id,
        name="John Doe",
        phone="+5511999999999",
        email="john@example.com",
        source="whatsapp",
    )
    assert contact.organization_id == org_id
    assert contact.name == "John Doe"
    assert contact.status == "new"


def test_deal_creation():
    org_id = uuid4()
    contact_id = uuid4()
    deal = Deal(
        organization_id=org_id,
        contact_id=contact_id,
        title="Imóvel Jardins",
        value=500000.0,
        stage="prospecting",
    )
    assert deal.organization_id == org_id
    assert deal.contact_id == contact_id
    assert deal.value == 500000.0
    assert deal.stage == "prospecting"
