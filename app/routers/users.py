from fastapi import FastAPI, HTTPException, Depends, APIRouter
from ..schemas import UserCreate, UserResponse
from typing import List
from ..utils import hash
from ..database import get_db
from ..models import User
from sqlalchemy.orm import Session


router = APIRouter(prefix="/users", tags=["Пользователи"])


@router.post("/", summary="Добавить пользователя", response_model=UserResponse)
def create_user(user: UserCreate, db: Session = Depends(get_db)):

    user.password = hash(user.password)

    existing_user = db.query(User).filter(User.username == user.username).first()
    if existing_user:
        raise HTTPException(
            status_code=400, detail="Пользователь с таким именем уже существует"
        )
    existing_user = db.query(User).filter(User.email == user.email).first()
    if existing_user:
        raise HTTPException(
            status_code=400, detail="Пользователь с такой почтой уже существует"
        )
    new_user = User(**user.model_dump())
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user


@router.get("/", summary="Посмотреть пользователей", response_model=List[UserCreate])
def get_users(db: Session = Depends(get_db)):
    users = db.query(User).all()

    if not users:
        raise HTTPException(status_code=404, detail="Пользователи не найдены")

    return users


@router.get(
    "/{user_id}", summary="Получить Пользователя по ID", response_model=UserResponse
)
def get_user(user_id: int, db: Session = Depends(get_db)):

    user = db.query(User).filter(User.id == user_id).first()

    if not user:
        raise HTTPException(status_code=404, detail="Пользователь не найден")

    return user
