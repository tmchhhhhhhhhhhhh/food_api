from typing import List, Optional, Literal
from pydantic import BaseModel, EmailStr
    
class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str

    class Config:
        orm_mode = True

class UserResponse(BaseModel):
    username: str
    email: EmailStr

    class Config:
        orm_mode = True


class UserLogin(BaseModel):
    username: str
    password: str



class FoodItemCreate(BaseModel):
    name: str
    price: float
    ingredients: List[str]


class FoodItemUpdate(FoodItemCreate):
    pass


class FoodItem(FoodItemCreate):
    owner_id: int


class FoodItemResponse(FoodItem):
    id: int

    class Config:
        orm_mode = True

class FoodVote(FoodItemResponse):
    votes: int

    class Config:
        orm_mode = True

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    id: Optional[str] = None



class VoteSchema(BaseModel):
    food_id: int
    dir: Literal[0,1]