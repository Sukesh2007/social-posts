from fastapi import FastAPI, Body, Response, HTTPException, Depends, APIRouter
from pydantic import BaseModel
from typing import List
from random import randrange
import psycopg2
from psycopg2.extras import RealDictCursor
from sqlalchemy.orm import Session
from .. import models,  schema, utils
from ..database import engine, get_db

router = APIRouter(tags=['Users'])

@router.post("/user/register", status_code=201, response_model=schema.Response_Reg)
def register(user: schema.Register, db: Session = Depends(get_db)):
    hashed_password = utils.hash_str(user.password)
    user.password = hashed_password
    new_reg = models.User(**user.model_dump())
    db.add(new_reg)
    db.commit()
    db.refresh(new_reg)
    return new_reg

@router.get("/user/get/{id}", response_model=schema.Response_Reg)
def get_user(id: int, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.id == id).first()

    if user == None:
        raise HTTPException(status_code=404, detail=f"User not found of id: {id}")
    
    return user