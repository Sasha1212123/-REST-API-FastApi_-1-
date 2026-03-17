from sqlalchemy import select, and_
from sqlalchemy.ext.asyncio import AsyncSession
from models import Advertisement
from typing import Optional
from schemas import AdvertisementCreate, AdvertisementUpdate

async def create_advertisement(session: AsyncSession, data: AdvertisementCreate):
    ad = Advertisement(**data.dict())
    session.add(ad)
    await session.commit()
    await session.refresh(ad)
    return ad

async def get_advertisement(session: AsyncSession, ad_id: int):
    result = await session.execute(select(Advertisement).where(Advertisement.id == ad_id))
    return result.scalar_one_or_none()

async def update_advertisement(session: AsyncSession, ad: Advertisement, data: AdvertisementUpdate):
    for field, value in data.dict(exclude_unset=True).items():
        setattr(ad, field, value)
    await session.commit()
    await session.refresh(ad)
    return ad

async def delete_advertisement(session: AsyncSession, ad: Advertisement):
    await session.delete(ad)
    await session.commit()

async def search_advertisements(session: AsyncSession, title: Optional[str]=None, author: Optional[str]=None, price_from: Optional[float]=None, price_to: Optional[float]=None):
    query = select(Advertisement)
    conditions = []
    if title:
        conditions.append(Advertisement.title.contains(title))
    if author:
        conditions.append(Advertisement.author == author)
    if price_from is not None:
        conditions.append(Advertisement.price >= price_from)
    if price_to is not None:
        conditions.append(Advertisement.price <= price_to)
    if conditions:
        query = query.where(and_(*conditions))
    result = await session.execute(query)
    return result.scalars().all()