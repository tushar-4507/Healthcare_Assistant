from fastapi import APIRouter, Depends, HTTPException, Response
from pymongo.errors import DuplicateKeyError
from ..core.database import users
from ..core.security import COOKIE, current_user, hasher, set_auth_cookie
from ..schemas import Login, Signup

router = APIRouter(prefix="/auth")

def public(u):
    return {"user": {"id": str(u["_id"]), "name": u["name"], "mobile": u["mobile"]}}

@router.post("/signup")
def signup(body: Signup, response: Response):
    user = {"name": body.name.strip(), "mobile": body.mobile, "password_hash": hasher.hash(body.password)}
    try:
        users.insert_one(user)
    except DuplicateKeyError:
        raise HTTPException(409, "Mobile number is already registered")
    set_auth_cookie(response, user["_id"])
    return public(user)

@router.post("/login")
def login(body: Login, response: Response):
    user = users.find_one({"mobile": body.mobile})
    if not user or not hasher.verify(body.password, user["password_hash"]):
        raise HTTPException(401, "Invalid mobile number or password")
    set_auth_cookie(response, user["_id"])
    return public(user)

@router.get("/me")
def me(user=Depends(current_user)):
    return public(user)

@router.post("/logout")
def logout(response: Response):
    response.delete_cookie(COOKIE)
    return {"message": "Logged out"}
