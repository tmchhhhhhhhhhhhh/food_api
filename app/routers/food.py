from fastapi import HTTPException, Depends, APIRouter
from ..schemas import FoodItemCreate, FoodItemUpdate, FoodItemResponse, FoodVote
from typing import List, Optional
from ..database import get_db
from ..models import FoodTable, Vote
from ..oauth2 import get_current_user
from sqlalchemy.orm import Session
from sqlalchemy import func


router = APIRouter(
    prefix="/food",
    tags=["Еда"]
)


@router.get("/", summary="Получить всю еду", response_model=List[FoodVote])
def read_food(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user),
    limit: int = 10,
    offset: int = 0,
    search: Optional[str] = ""
):
    
    results = (
        db.query(FoodTable, func.count(Vote.food_id).label("votes"))
        .join(Vote, Vote.food_id == FoodTable.id, isouter=True)
        .filter(FoodTable.name.contains(search))
        .group_by(FoodTable.id)
        .offset(offset)
        .limit(limit)
        .all()
    )

    response = [
        FoodVote(
            id=food.id,
            name=food.name,
            price=food.price,
            ingredients=food.ingredients,
            owner_id=food.owner_id,
            votes=votes
        )
        for food, votes in results
    ]

    return response


@router.get("/{item_id}", summary="Получить еду по ID", response_model=FoodVote)
def read_food_item(
    item_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    
    result = (
        db.query(FoodTable, func.count(Vote.food_id).label("votes"))
        .join(Vote, Vote.food_id == FoodTable.id, isouter=True)
        .filter(FoodTable.id == item_id)
        .group_by(FoodTable.id)
        .first()
    )

    if not result:
        raise HTTPException(status_code=404, detail="Еда не найдена")

    food, votes = result

    response = FoodVote(
        id=food.id,
        name=food.name,
        price=food.price,
        ingredients=food.ingredients,
        owner_id=food.owner_id,
        votes=votes
    )

    return response


@router.post("/", summary="Добавить еду", response_model=FoodItemResponse)
def create_food(newFood: FoodItemCreate, db: Session = Depends(get_db),
                 current_user: int = Depends(get_current_user)):

    created_food = FoodTable(owner_id=current_user.id, **newFood.model_dump())

    db.add(created_food)
    db.commit()
    db.refresh(created_food)
    return created_food


@router.delete("/{item_id}", summary="Удалить еду по ID", response_model=int)
def delete_food_item(item_id: int, db: Session = Depends(get_db),
                 current_user: int = Depends(get_current_user)):

    deleted_id = db.query(FoodTable).filter(FoodTable.id == item_id).first()

    if not deleted_id:
        raise HTTPException(status_code=404, detail="Еда не найдена")
    
    if deleted_id.owner_id != current_user.id:
        raise HTTPException(status_code=403, detail="Не авторизован")
    
    deleted_id = deleted_id.delete()

    db.commit()
    
    return deleted_id       
        

@router.put("/{item_id}", summary="Обновить еду по ID", response_model=FoodItemResponse)
def update_food_item(
    item_id: int,
    updatedFood: FoodItemUpdate,
    db: Session = Depends(get_db),
    current_user: int = Depends(get_current_user)
):
    food = db.query(FoodTable).filter(FoodTable.id == item_id).first()

    if not food:
        raise HTTPException(status_code=404, detail="Еда не найдена")
    
    if food.owner_id != current_user.id:
        raise HTTPException(status_code=403, detail="Не авторизован")

    food.name = updatedFood.name
    food.price = updatedFood.price
    food.ingredients = updatedFood.ingredients

    db.commit()
    db.refresh(food)

    return food
