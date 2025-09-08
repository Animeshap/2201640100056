import string
import random
from datetime import datetime, timedelta
from sqlalchemy.orm import Session
from models import ShortURL, Click



def generate_shortcode(length: int = 6) -> str:
    chars = string.ascii_letters + string.digits
    return ''.join(random.choice(chars) for _ in range(length))



def create_shorturl(db: Session, original_url: str, validity: int = None, shortcode: str = None) -> ShortURL:
   
    if not shortcode:
        shortcode = generate_shortcode()
        while db.query(ShortURL).filter(ShortURL.shortcode == shortcode).first():
            shortcode = generate_shortcode()

  
    existing = db.query(ShortURL).filter(ShortURL.shortcode == shortcode).first()
    if existing:
        raise FileExistsError("Shortcode already exists")

    
    expiry_at = None
    if validity:
        expiry_at = datetime.utcnow() + timedelta(days=validity)

    short = ShortURL(
        original_url=original_url,
        shortcode=shortcode,
        expiry_at=expiry_at
    )
    db.add(short)
    db.commit()
    db.refresh(short)
    return short


def get_shorturl(db: Session, shortcode: str) -> ShortURL:
    return db.query(ShortURL).filter(ShortURL.shortcode == shortcode).first()



def add_click_and_get_redirect(db: Session, short: ShortURL, ip=None, referrer=None, user_agent=None):
    click = Click(
        shorturl_id=short.id,
        ip=ip,
        referrer=referrer,
        user_agent=user_agent
    )
    db.add(click)
   
    short.click_count = (short.click_count or 0) + 1
    db.commit()
    db.refresh(short)
    return short.original_url
