# core/security.py


from pwdlib import PasswordHash
from pwdlib.hashers.bcrypt import BcryptHasher
from datetime import datetime, timedelta, UTC
from jose import jwt
from src.core.config import settings

def create_access_token(data: dict, expires_delta: timedelta):
    to_encode = data.copy()
    expire = datetime.now(UTC) + expires_delta
    to_encode.update({"exp": expire})
    return jwt.encode(
        to_encode,
        settings.SECRET_KEY,
        algorithm=settings.ALGHORITM
    )

pwd_hash = PasswordHash((BcryptHasher(),))

#---hash_password---#
def hash_password(password: str) -> str:
    return pwd_hash.hash(password)

#---verify_password---#
def verify_password(plain: str, hashed: str) -> bool:
    return pwd_hash.verify(plain, hashed)
