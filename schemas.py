from pydantic import BaseModel, HttpUrl
from typing import List, Optional
from datetime import datetime



class CreateShortURLRequest(BaseModel):
    url: HttpUrl
    validity: Optional[int] = None  # validity in days
    shortcode: Optional[str] = None



class CreateShortURLResponse(BaseModel):
    short_link: str
    expiry: Optional[datetime]



class ClickInfo(BaseModel):
    timestamp: datetime
    ip: Optional[str]
    referrer: Optional[str]
    user_agent: Optional[str]



class StatsResponse(BaseModel):
    original_url: str
    shortcode: str
    created_at: datetime
    expiry_at: Optional[datetime]
    total_clicks: int
    clicks: List[ClickInfo] = []
