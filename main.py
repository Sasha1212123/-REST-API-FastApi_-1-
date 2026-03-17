from typing import Optional, List
from fastapi import FastAPI, HTTPException, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession
from database import SessionLocal, engine, Base
import models, crud, schemas

app = FastAPI(title="FastAPI Advertisements API")

async def get_session():
    async with SessionLocal() as session:
        yield session

@app.on_event("startup")
async def on_startup():
    # create tables
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

@app.post("/advertisement", response_model=schemas.AdvertisementResponse, status_code=201)
async def create_ad(ad: schemas.AdvertisementCreate, session: AsyncSession = Depends(get_session)):
    return await crud.create_advertisement(session, ad)

@app.get("/advertisement/{ad_id}", response_model=schemas.AdvertisementResponse)
async def get_ad(ad_id: int, session: AsyncSession = Depends(get_session)):
    ad = await crud.get_advertisement(session, ad_id)
    if not ad:
        raise HTTPException(status_code=404, detail="Advertisement not found")
    return ad

@app.patch("/advertisement/{ad_id}", response_model=schemas.AdvertisementResponse)
async def update_ad(ad_id: int, data: schemas.AdvertisementUpdate, session: AsyncSession = Depends(get_session)):
    ad = await crud.get_advertisement(session, ad_id)
    if not ad:
        raise HTTPException(status_code=404, detail="Advertisement not found")
    return await crud.update_advertisement(session, ad, data)

@app.delete("/advertisement/{ad_id}", status_code=204)
async def delete_ad(ad_id: int, session: AsyncSession = Depends(get_session)):
    ad = await crud.get_advertisement(session, ad_id)
    if not ad:
        raise HTTPException(status_code=404, detail="Advertisement not found")
    await crud.delete_advertisement(session, ad)
    return

@app.get("/advertisement", response_model=List[schemas.AdvertisementResponse])
async def search_ads(
    title: Optional[str] = Query(None),
    author: Optional[str] = Query(None),
    price_from: Optional[float] = Query(None),
    price_to: Optional[float] = Query(None),
    session: AsyncSession = Depends(get_session)
):
    return await crud.search_advertisements(session, title=title, author=author, price_from=price_from, price_to=price_to)