from pydantic import BaseModel, EmailStr
from typing import Optional


class UserOut(BaseModel):
    id : int
    email : EmailStr

class Vote(BaseModel):
    post_id : int
    dir : int




class PostBase(BaseModel):
    title: str
    content: str
    published : bool=True



class PostCreate(PostBase):
    pass


class Post(PostBase):
    id : int 
    owner : UserOut
  

class Postout(BaseModel):
    Post: Post
    votes : int 


class UserCreate(BaseModel):
    email: EmailStr
    password : str




class UserLogin(BaseModel):
    email : EmailStr
    password : str


class Token(BaseModel):
    access_token : str
    token_type : str
    


class TokenData(BaseModel):
    id : Optional[int] = None 