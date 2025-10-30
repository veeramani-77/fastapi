from pydantic import BaseModel

class todoBase(BaseModel):
    title:str
    description:str| None=None
    completed:bool=False

class TodoCreate(todoBase):
    pass 
class Todo(todoBase):
 id:int
 class config:
    orm_mode=True
 