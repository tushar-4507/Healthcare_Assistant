from datetime import datetime, timedelta, timezone
import jwt
from bson import ObjectId
from fastapi import Cookie, HTTPException
from pwdlib import PasswordHash
from . import config
from .database import users

hasher = PasswordHash.recommended()
COOKIE = "healthchat_token"

def set_auth_cookie(response, user_id):
    exp = datetime.now(timezone.utc) + timedelta(minutes=config.JWT_EXPIRE_MINUTES)
    token = jwt.encode({"sub": str(user_id), "exp": exp}, config.JWT_SECRET, algorithm="HS256")
    response.set_cookie(COOKIE, token, httponly=True, secure=config.COOKIE_SECURE,
                        samesite=config.COOKIE_SAMESITE, max_age=config.JWT_EXPIRE_MINUTES * 60)

def current_user(token: str | None = Cookie(None, alias=COOKIE)):
    try:
        user_id = ObjectId(jwt.decode(token or "", config.JWT_SECRET, algorithms=["HS256"])["sub"])
    except Exception:
        raise HTTPException(401, "Not authenticated")
    user = users.find_one({"_id": user_id})
    if not user:
        raise HTTPException(401, "User not found")
    return user
