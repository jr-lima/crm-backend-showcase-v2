#!/usr/bin/env python
"""Seed development data"""
import asyncio
from uuid import uuid4
from src.shared.database import create_db_and_tables, async_session_maker
from src.domain.entities import Organization, User
from src.shared.config import get_settings
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


async def seed():
    await create_db_and_tables()
    
    async with async_session_maker() as session:
        org = Organization(
            id=uuid4(),
            name="Demo Organization",
            slug="demo",
        )
        session.add(org)
        
        user = User(
            id=uuid4(),
            organization_id=org.id,
            email="demo@example.com",
            hashed_password=pwd_context.hash("demo123456"),
            full_name="Demo User",
            role="admin",
        )
        session.add(user)
        
        await session.commit()
        print(f"Created organization: {org.name} ({org.id})")
        print(f"Created user: {user.email} ({user.id})")


if __name__ == "__main__":
    asyncio.run(seed())
