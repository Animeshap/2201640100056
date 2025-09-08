from fastapi import FastAPI, Depends, HTTPException, Request
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session
from datetime import datetime
import os

from database import engine, Base, get_db  
import models, schemas, crud
from logging_middleware import LoggingMiddleware


Base.metadata.create_all(bind=engine)


app = FastAPI(title="URL Shortener Microservice")


app.add_middleware(LoggingMiddleware)

BASE_URL = os.environ.get("BASE_URL", "http://localhost:8000")


@app.post("/shorturls", response_model=schemas.CreateShortURLResponse, status_code=201)
def create_shorturl(payload: schemas.CreateShortURLRequest, db: Session = Depends(get_db)):
    try:
        short = crud.create_shorturl(db, payload.url, payload.validity, payload.shortcode)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except FileExistsError as e:
        raise HTTPException(status_code=409, detail=str(e))

    return schemas.CreateShortURLResponse(
        short_link=f"{BASE_URL}/{short.shortcode}",
        expiry=short.expiry_at,
    )


@app.get("/shorturls/{shortcode}", response_model=schemas.StatsResponse)
def get_stats(shortcode: str, db: Session = Depends(get_db)):
    short = crud.get_shorturl(db, shortcode)
    if not short:
        raise HTTPException(status_code=404, detail="Shortcode not found")

    clicks = [
        schemas.ClickInfo(
            timestamp=c.timestamp,
            ip=c.ip,
            referrer=c.referrer,
            user_agent=c.user_agent,
        )
        for c in short.clicks
    ]

    return schemas.StatsResponse(
        original_url=short.original_url,
        shortcode=short.shortcode,
        created_at=short.created_at,
        expiry_at=short.expiry_at,
        total_clicks=short.click_count or 0,
        clicks=clicks,
    )


@app.get("/{shortcode}")
def redirect(shortcode: str, request: Request, db: Session = Depends(get_db)):
    short = crud.get_shorturl(db, shortcode)
    if not short:
        raise HTTPException(status_code=404, detail="Shortcode not found")

    if short.expiry_at and short.expiry_at < datetime.utcnow():
        raise HTTPException(status_code=410, detail="Link expired")

    ip = request.client.host if request.client else None
    referrer = request.headers.get("referer") or request.headers.get("referrer")
    user_agent = request.headers.get("user-agent")

    crud.add_click_and_get_redirect(
        db, short, ip=ip, referrer=referrer, user_agent=user_agent
    )

    return RedirectResponse(url=short.original_url, status_code=302)
