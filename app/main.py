from fastapi import FastAPI
from . import models
from .database import engine
from .routers import posts, users, auth, votes
from .config import settings
from fastapi.middleware.cors import CORSMiddleware

print(settings.database_username)

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

origins = ["*"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(posts.router)
app.include_router(users.router)
app.include_router(auth.router)
app.include_router(votes.router)

@app.get("/")
async def root():  
    return {"message" : "Hello World"}

# async is used for the background communication for example we have to communicte with db
# there is no problem in using without it also
# the name of the function need not be root
# the data we return is sent to the server
# fastapi will automatically converts dict to json
# decorator: @app.get("/") :- [GET REQUESTS]
# uvicorn main:app --reload main[file name], app[instance], [--reload save to change web] 
# if there are more than 2 same api  endpoint with different return then the 1st one will get preffered
# to get the posted data we get it from the Body() where ... means all the fields 
# pydantic is used for defining the schema / model (not in Fast API)
# By seeing there is no arguments for initialisation but the BaseModel takes care of it  
# Optional[int] means whether the type is int or None
# new_post is a pydantic model to convert it to the dict -> new_post.dict()
# 204 status code is used to delete a posts that does not return the body