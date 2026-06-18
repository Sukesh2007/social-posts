from pydantic import BaseModel, EmailStr, Field
from typing import Optional, Annotated
from datetime import datetime

class Post(BaseModel):
    title: str
    content: str
    published: bool = True
    rating: Optional[int] = None

class LocalPost(BaseModel):
    title: str
    content: str
    published: bool

class Response_Reg(BaseModel):
    id: int
    email: EmailStr
    created_at: datetime

    class Config:
        from_attributes = True

class Response_Post(BaseModel):
    id: int
    title: str
    content: str
    published: bool
    created_at: datetime
    owner: Response_Reg

    class Config:
        from_attributes = True

class Register(BaseModel):
    email: EmailStr
    password: str



class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    id: Optional[int]

class Vote(BaseModel):
    post_id: int
    dir: Annotated[int, Field(le=1)]

class PostVote(BaseModel):
    Post: Response_Post
    votes: int 

    class Config:
        form_attributes=True



