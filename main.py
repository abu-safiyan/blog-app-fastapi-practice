from fastapi import FastAPI, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from datababse import engine, localSession, dummy_user
from models import Base, Blog
from schemas import BlogInput, BlogResponse
from authentication import create_token, verify_token, hash_password, verify_password
from fastapi.security import OAuth2PasswordRequestForm

Base.metadata.create_all(engine)

app = FastAPI()

def get_db():
    db = localSession()
    try:
        yield db
    finally:
        db.close()

@app.get('/')
def home():
    return {'message':'Blog API started...'}

@app.post('/login')
def login(form_data:OAuth2PasswordRequestForm=Depends()):
    user = dummy_user.get(form_data.username)
    if not user or not verify_password(form_data.password, user.get('hashed_password')):
        raise HTTPException(
            status_code=401,
            detail='Invalid Username or Password!'
        )
    return {
        'access_token': create_token({'sub':form_data.username}),
        'token_type': 'bearer'
    }

# Create blog
@app.post('/create-blog', response_model=BlogResponse)
def create_blog(blog:BlogInput, db:Session=Depends(get_db), user=Depends(verify_token)):
    new_blog = Blog(title=blog.title, content=blog.content)
    db.add(new_blog)
    db.commit()
    return new_blog

# Read all blogs
@app.get('/blogs')
def get_blogs(page:int=1, limit:int=5, search:str=Query(default=''), db:Session=Depends(get_db)):
    query =  db.query(Blog)
    if search:
        query = query.filter(Blog.title.ilike(f'%{search}%'))
    start = (page-1)*limit
    total = query.count()
    blogs = query.offset(start).limit(limit).all()
    return {
        'page': page,
        'limit': limit,
        'total': total,
        'blogs': blogs
    }

@app.get('/blogs/{blog_id}', response_model=BlogResponse)
def get_blog(blog_id:int, db:Session=Depends(get_db)):
    blog = db.query(Blog).filter(Blog.id==blog_id).first()
    if not blog:
        raise HTTPException(404, f'Blog not found with id: {blog_id}')
    return blog

@app.put('/update-blog/{blog_id}', response_model=BlogResponse)
def update_blog(blog_id:int, new_blog:BlogInput, db:Session=Depends(get_db), user=Depends(verify_token)):
    existing_blog = db.query(Blog).filter(Blog.id==blog_id).first()
    if not existing_blog:
        raise HTTPException(404, f'Blog not found with id: {blog_id}')
    existing_blog.title = new_blog.title
    existing_blog.content = new_blog.content
    db.commit()
    return existing_blog

@app.delete('/delete-blog/{blog_id}')
def delete_blog(blog_id:int, db:Session=Depends(get_db), user=Depends(verify_token) ):
    blog = db.query(Blog).filter(Blog.id==blog_id)
    if not blog.first():
        raise HTTPException(404, f'Blog not found with id: {blog_id}')
    blog.delete()
    db.commit()
    return {'message': f'Blog deleted with id: {blog_id}'}


