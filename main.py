from fastapi import FastAPI,Depends,HTTPException
from sqlalchemy.orm import Session
from database import sessionLocal
from model import Todo as todoModal
from schemas import Todo as TodoSchemas,TodoCreate

app =FastAPI()

def get_db():
  db=sessionLocal()
  try:
    yield db
  finally:
    db.close()


#post create 

@app.post("/createtodo",response_model=TodoSchemas)
def create(todo:TodoCreate, db:Session=Depends(get_db)):
  db_todo=todoModal(**todo.dict())
  db.add(db_todo)
  db.commit()
  db.refresh(db_todo)
  return db_todo 

@app.get("/todos",response_model=list[TodoSchemas])
def getTodo(db:Session=Depends(get_db)):
  return db.query(todoModal)

@app.get("/todos/{todo_id}",response_model=TodoSchemas)

def singletoto(todo_id:int,db:Session=Depends(get_db)):
 todo= db.query(todoModal).filter(todoModal.id==todo_id).first()
 if not todo:
   raise HTTPException(status_code=404,detail="id not found")
 
 return todo

@app.put("/todos/{todo_id}",response_model=TodoSchemas)
def update_todo(todo_id:int, updated:TodoCreate ,db:Session=Depends(get_db)):
 todo= db.query(todoModal).filter(todoModal.id==todo_id).first()
 if not todo:
   raise HTTPException(status_code=404,detail="not found")
 for key,value in updated.dict().items():
   setattr(todo,key,value)
   db.commit()
   db.refresh(todo)
   return todo
 
@app.delete("/todos/{id}")
def dele(id:int,db:Session=Depends(get_db)):  
  todo= db.query(todoModal).filter(todoModal.id==id).first()
  if not todo:
   raise HTTPException(status_code=404,detail="not found")
  db.delete(todo)
  db.commit()
  return {"message:delete succesfully"}
  