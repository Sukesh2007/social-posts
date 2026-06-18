from fastapi import FastAPI, Body, Response, HTTPException, Depends, APIRouter
from pydantic import BaseModel
from typing import List, Optional
from random import randrange
# import psycopg2
# from psycopg2.extras import RealDictCursor
from sqlalchemy.orm import Session
from .. import models,  schema, oauth
from ..database import engine, get_db
from sqlalchemy import func


# try:
#     conn = psycopg2.connect(host='localhost', database='fastapi', user='postgres', password='Svs@sql123', cursor_factory=RealDictCursor)
#     cursor = conn.cursor()
#     print("Connection is successfull!")
# except Exception as errors:
#     print("Connection failed")
#     print("Errors: ", errors)

router = APIRouter(tags=['Posts'])

# @app.post("/post")
# def send_post(payload: dict = Body(...)):
#     print(payload)
#     return {'message': f'title {payload['title']} content {payload['content']}'}

# @router.get("/sqlalchemy", response_model=List[schema.Response_Post])

@router.get("/sqlalchemy", response_model=List[schema.PostVote])
def test_posts(db: Session = Depends(get_db), Limit = 10, offset: int = 0, search: Optional[str]=""):
    post = db.query(models.Post).filter(models.Post.content.contains(search)).limit(Limit).offset(offset)

    results = db.query(models.Post, func.count(models.Votes.post_id).label("votes")).join(models.Votes, models.Votes.post_id == models.Post.id, isouter=True).group_by(models.Post.id).filter(models.Post.content.contains(search)).limit(Limit).offset(offset).all()

    return results

@router.post("/createposts")
def create_post(new_post: schema.Post):
    print(new_post)
    print(new_post.title)
    return {"data": new_post}

@router.post("/post/local", status_code=201, response_model=schema.Response_Post)
def send_post(post: schema.LocalPost, db: Session = Depends(get_db), user_id: int = Depends(oauth.get_current_user)):
    new_post = models.Post(owner_id=user_id, **post.model_dump())
    db.add(new_post)
    db.commit()
    db.refresh(new_post)
    print(user_id)
    # cursor.execute("""INSERT INTO social_media (title, content, published) VALUES (%s, %s, %s) RETURNING *""", (post.title, post.content, post.published))
    # new_post = cursor.fetchone()
    # conn.commit()

    # my_posts.routerend(post.model_dump())
    # my_posts[len(my_posts)-1]['id'] = randrange(0, 1000000)
    # print(my_posts)
    return new_post

@router.get("/post/{id}")
def get_post(id: int, db: Session = Depends(get_db), user_id: int = Depends(oauth.get_current_user)):
    # post = find_post(id)
    # cursor.execute("""SELECT * FROM social_media WHERE id = %s""", (str(id)))
    # post = cursor.fetchone()

    post = db.query(models.Post).filter(models.Post.id == id).first()
    if not post:
        raise HTTPException(status_code=404, detail=f"post with id: {id} not found")
        # response.status_code = 404
        # return {'message': f"post with id: {id} not found"}
    return {"data": post}

@router.delete("/posts/{id}")
def delete_post(id: int, db: Session = Depends(get_db), user_id: int = Depends(oauth.get_current_user)):
    # index = find_posts_index(id)
    # if index != -1:
       # my_posts.pop(index)
    # response.status_code=204
        # return {"message": "deleted"}
    # response.status_code=404

    # cursor.execute("""DELETE FROM social_media WHERE id = %s RETURNING *""", (str(id)))    
    # deleted_post = cursor.fetchone()
    # conn.commit()

    delete_query = db.query(models.Post).filter(models.Post.id == id)
    delete_post = delete_query.first()
    if delete_post == None:
        raise HTTPException(status_code=404, detail={"message": f"not present id: {id}"})
    else:
        if delete_post.owner_id != user_id:
            raise HTTPException(status_code=403, detail="Forbidden in deleting that posts")
        delete_query.delete(synchronize_session=False)
        db.commit()
        return {"message": "deleted"}

# @router.get("/get/posts")
# def get_posts():
#     cursor.execute("""SELECT * FROM social_media""")
#     posts = cursor.fetchall()
#     return {"data": posts}
        
@router.put("/update/post/{id}")
def update(id: int, post: schema.LocalPost, db: Session = Depends(get_db),  user_id: int = Depends(oauth.get_current_user)):

    post_query = db.query(models.Post).filter(models.Post.id == id)
    post = post_query.first()
    if post is None:
        raise HTTPException(status_code=404, detail=f"There is no id: {id} found")

    if post.owner_id != user_id:
        raise HTTPException(status_code=403, detail="Forbidden in updating that post")
    post_query.update(post.model_dump(), synchronize_session=False)
    db.commit()

    # index = find_posts_index(id)
    # if index == -1 :
    #     return {"mssage": "Invalid posts"}
    # new_post = post.model_dump()
    # new_post['id'] = id
    # my_posts[index] = new_post
    return {"data": post_query.first()}