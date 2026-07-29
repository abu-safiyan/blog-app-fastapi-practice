from pydantic import BaseModel

class BlogInput(BaseModel):
    title:str
    content:str

class BlogResponse(BaseModel):
    id:int
    title:str
    content:str
