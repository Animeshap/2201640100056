from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Text
from sqlalchemy.orm import relationship
from datetime import datetime
from database import Base  

class ShortURL(Base):
    __tablename__ = "shorturls"

    id = Column(Integer, primary_key=True, index=True)
    shortcode = Column(String(64), unique=True, index=True, nullable=False)
    original_url = Column(Text, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    expiry_at = Column(DateTime, nullable=True)
    click_count = Column(Integer, default=0)

    clicks = relationship("Click", back_populates="shorturl", cascade="all, delete-orphan")


class Click(Base):
    __tablename__ = "clicks"

    id = Column(Integer, primary_key=True, index=True)
    shorturl_id = Column(Integer, ForeignKey("shorturls.id"), nullable=False)
    timestamp = Column(DateTime, default=datetime.utcnow)
    ip = Column(String(45))
    referrer = Column(String(1024))
    user_agent = Column(String(1024))

    shorturl = relationship("ShortURL", back_populates="clicks")
