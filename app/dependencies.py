from fastapi import Query, Depends
from sqlalchemy.orm import Session
from app.security import get_current_user_id
from app.database import get_db
from app.models import User

def pagination(skip: int = Query(default=0, ge=0), limit: int = Query(default=10, gt=0,le=100)):
    return {"skip": skip, "limit": limit}


def get_current_user(user_id:int = Depends(get_current_user_id),db:Session=Depends(get_db)):
    user=db.get(User,user_id)
    if user is None:
        from fastapi import HTTPException,status

        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="User not found",headers={"WWW-Authenticate":"Bearer"})
    return user

