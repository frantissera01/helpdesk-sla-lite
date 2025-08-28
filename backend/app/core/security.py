# backend/app/core/security.py
from datetime import datetime, timedelta, timezone
from typing import Final
from jose import jwt
from passlib.context import CryptContext
from app.core.config import settings  # <-- instancia tipada

ALGO: Final[str] = "HS256"
pwd_ctx: Final[CryptContext] = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_password(p: str) -> str:
    return pwd_ctx.hash(p)

def verify_password(p: str, hashed: str) -> bool:
    return pwd_ctx.verify(p, hashed)

def create_access_token(sub: str) -> str:
    exp = datetime.now(timezone.utc) + timedelta(minutes=settings.JWT_EXPIRE_MINUTES)
    return jwt.encode({"sub": sub, "exp": exp}, settings.JWT_SECRET, algorithm=ALGO)
