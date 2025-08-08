from fastapi import FastAPI, HTTPException, Depends, APIRouter
from ..models import Vote
from ..schemas import VoteSchema
from ..database import get_db
from ..oauth2 import get_current_user
from sqlalchemy.orm import Session


router = APIRouter(prefix="/vote", tags=["Понравившиеся"])


@router.post("/", status_code=201)
def vote(vote: VoteSchema, db: Session = Depends(get_db),
          current_user: int = Depends(get_current_user)):
    
    vote_query = db.query(Vote).filter(Vote.food_id == vote.food_id,
                               Vote.user_id == current_user.id)
    found_vote = vote_query.first()
    if (vote.dir == 1):
        if found_vote:
            raise HTTPException(status_code=409, detail=
                                f"Пользователь {current_user.id} уже лайкнул еду {vote.food_id}")
        new_vote = Vote(food_id=vote.food_id, user_id=current_user.id)
        db.add(new_vote)
        db.commit()
        return {"message": "succesfully added vote"}
    else:
        if not found_vote:
            raise HTTPException(status_code=404, detail="Не найдено")
        
        vote_query.delete(synchronize_session=False)
        db.commit()
        return {"message": "succesfully deleted vote"}

