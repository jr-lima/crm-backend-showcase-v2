"""Repository interfaces (Ports)"""
from abc import ABC, abstractmethod
from typing import Optional, List
from uuid import UUID
from src.domain.entities import Organization, User, Contact, Deal, WhatsAppMessage


class OrganizationRepository(ABC):
    @abstractmethod
    async def create(self, org: Organization) -> Organization: ...
    
    @abstractmethod
    async def get_by_id(self, org_id: UUID) -> Optional[Organization]: ...
    
    @abstractmethod
    async def get_by_slug(self, slug: str) -> Optional[Organization]: ...
    
    @abstractmethod
    async def list_all(self, limit: int = 100, offset: int = 0) -> List[Organization]: ...


class UserRepository(ABC):
    @abstractmethod
    async def create(self, user: User) -> User: ...
    
    @abstractmethod
    async def get_by_id(self, user_id: UUID) -> Optional[User]: ...
    
    @abstractmethod
    async def get_by_email(self, email: str) -> Optional[User]: ...
    
    @abstractmethod
    async def list_by_organization(self, org_id: UUID) -> List[User]: ...


class ContactRepository(ABC):
    @abstractmethod
    async def create(self, contact: Contact) -> Contact: ...
    
    @abstractmethod
    async def get_by_id(self, contact_id: UUID) -> Optional[Contact]: ...
    
    @abstractmethod
    async def get_by_phone(self, org_id: UUID, phone: str) -> Optional[Contact]: ...
    
    @abstractmethod
    async def list_by_organization(
        self, org_id: UUID, status: Optional[str] = None, limit: int = 50, offset: int = 0
    ) -> List[Contact]: ...
    
    @abstractmethod
    async def update(self, contact: Contact) -> Contact: ...


class DealRepository(ABC):
    @abstractmethod
    async def create(self, deal: Deal) -> Deal: ...
    
    @abstractmethod
    async def get_by_id(self, deal_id: UUID) -> Optional[Deal]: ...
    
    @abstractmethod
    async def list_by_organization(
        self, org_id: UUID, stage: Optional[str] = None, limit: int = 50, offset: int = 0
    ) -> List[Deal]: ...
    
    @abstractmethod
    async def update(self, deal: Deal) -> Deal: ...


class WhatsAppMessageRepository(ABC):
    @abstractmethod
    async def create(self, message: WhatsAppMessage) -> WhatsAppMessage: ...
    
    @abstractmethod
    async def get_by_message_id(self, message_id: str) -> Optional[WhatsAppMessage]: ...
    
    @abstractmethod
    async def list_by_contact(self, contact_id: UUID, limit: int = 100) -> List[WhatsAppMessage]: ...
