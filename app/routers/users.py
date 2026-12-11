from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.auth import check_password, get_current_user, hash_password, make_token
from app.database import get_db
from app.models import User
from app.schemas import UserIn, UserOut

router = APIRouter(tags=["users"])


@router.post("/users", status_code=201, response_model=UserOut)
def register(body: UserIn, db: Session = Depends(get_db)):
    if db.scalar(select(User).where(User.name == body.name)):
        raise HTTPException(409, "This name is taken")
    user = User(name=body.name, password_hash=hash_password(body.password))
    db.add(user)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(409, "This name is taken")
    db.refresh(user)
    return user


@router.post("/auth/token")
def login(form: Annotated[OAuth2PasswordRequestForm, Depends()], db: Session = Depends(get_db)):
    user = db.scalar(select(User).where(User.name == form.username))
    if user is None or not check_password(form.password, user.password_hash):
        raise HTTPException(401, "Wrong name or password", headers={"WWW-Authenticate": "Bearer"})
    return {"access_token": make_token(user.name), "token_type": "bearer"}


@router.get("/users/me", response_model=UserOut)
def me(user: User = Depends(get_current_user)):
    return user
