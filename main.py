from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from database import engine, sessionLocal
import models,schemas
from auth import create_token,verify_token

models.Base.metadata.create_all(bind=engine)

app = FastAPI()


#DB Dependency
def get_db():
    db = sessionLocal()
    try:
        yield db
    finally:
        db.close()


#Login API
@app.post("/login")
def login():
    return {
        "access_token": create_token({"user":"admin"}),
        "token_type": "bearer"
    }


#Home
@app.get('/')
def home():
    return {
        "message":"Hello From FastAPI"
    }
    
    
#Create Blog (Protected)
@app.post("/blogs", response_model=schemas.BlogResponse)
def create_blog(blog:schemas.BlogCreate, db: Session =Depends(get_db), user: dict = Depends(verify_token)):
    new_blog = models.Blog(
        title = blog.title,
        content = blog.content,
        status = blog.status
    )
    db.add(new_blog)
    db.commit()
    db.refresh(new_blog)
    return new_blog


#Read all Blog
@app.get("/blogs", response_model=list[schemas.BlogResponse])
def get_blogs(db: Session = Depends(get_db)):
    return db.query(models.Blog).all()


#Read one Blog
@app.get("/blogs/{id}", response_model=schemas.BlogResponse)
def get_blog(id:int, db: Session = Depends(get_db)):
    blog =  db.query(models.Blog).filter(models.Blog.id == id).first()
    
    if not blog:
        raise HTTPException(
            status_code= 404,
            detail="Blog Not Found!"
        )
    
    return blog


#Update Blog API (Protected)
@app.put("/blogs/{id}", response_model=schemas.BlogResponse)
def update_blog(id: int,blog: schemas.BlogCreate ,db: Session = Depends(get_db), user: dict = Depends(verify_token)):
    exitsing_blog =  db.query(models.Blog).filter(models.Blog.id == id).first()

    if not exitsing_blog:
        raise HTTPException(
            status_code= 404,
            detail="Blog Not Found!"
        )

    exitsing_blog.title = blog.title
    exitsing_blog.content = blog.content
    exitsing_blog.status = blog.status
    db.add(exitsing_blog) 
    db.commit()
    db.refresh(exitsing_blog)
    return exitsing_blog
    
    
# #Delete Blog API (Protected)
@app.delete("/blogs/{id}")
def delete_blog(id: int, db: Session = Depends(get_db), user: dict = Depends(verify_token)):
        delete_blog =  db.query(models.Blog).filter(models.Blog.id == id).first()
        if not delete_blog:
            raise HTTPException(
                status_code= 404,
                detail="Blog Not Found!"
            )
        
        db.delete(delete_blog)
        db.commit()
        return {
            "message": "delet blog Successfully",
            "data":delete_blog
        }
    
    
