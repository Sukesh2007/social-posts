from fastapi import APIRouter, status, HTTPException, Response, Depends
from .. import database, models, utils, schema, oauth
from sqlalchemy.orm import Session
from fastapi.security.oauth2 import OAuth2PasswordRequestForm

router = APIRouter(tags=['Auhentication'])

@router.post("/login")
def login( user_login: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(database.get_db)):

    user = db.query(models.User).filter(models.User.email == user_login.username).first()

    if user == None:
        raise HTTPException(status_code=404, detail="No user found with this email")
    
    if not utils.verify(user_login.password, user.password):
        raise HTTPException(status_code=404, detail="Invalid Password!")
    
    encoded_token = oauth.create_access_token(data={"user_id": user.id})

    return {"encode_token": encoded_token, "type": "bearer"}

