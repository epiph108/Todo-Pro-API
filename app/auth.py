from datetime import datetime, timedelta, timezone
import jwt 
from pwd import PasswordHash
from app.config import settings

password_hasher = PasswordHash.recommend()

def hash_password(password : str) -> str:
  return password_hasher.hash(password)

def verify_password(password : str, verify_password : str) -> str:
  return password_hasher.verify(password, verify_password)

def create_access_token(user_id: int) -> str:
    expire = datetime.now(timezone.utc) + timedelta(
        minutes=settings.access_token_expire_minutes
    )
    payload = {"sub": str(user_id), "exp": expire}
    return jwt.encode(payload, settings.secret_key, algorithm=settings.algorithm)