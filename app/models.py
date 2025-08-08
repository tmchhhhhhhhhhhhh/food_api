from .database import Base
from sqlalchemy import Column, Integer, String, Float, ARRAY, ForeignKey


class FoodTable(Base):
    __tablename__ = "food"
    id = Column(Integer, primary_key=True, index=True, nullable=False)
    name = Column(String, nullable=False)
    price = Column(Float, nullable=False)
    ingredients = Column(ARRAY(String), nullable=False)

    owner_id = Column(
        Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False
    )

    class Config:
        orm_mode = True

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True, nullable=False)
    username = Column(String, unique=True, nullable=False)
    email = Column(String, unique=True, nullable=False)
    password = Column(String, nullable=False)

class Vote(Base):
    __tablename__ = "votes"
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), primary_key=True)
    food_id = Column(Integer, ForeignKey("food.id", ondelete="CASCADE"), primary_key=True)