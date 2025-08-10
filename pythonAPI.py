from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

user_db = {
    1: {"name":"Anoop", "age":30},
    2: {"name":"Sample Name", "age":31},
    3: {"name":"Other name", "age":32},
}

class User(BaseModel):
    name: str
    age: int

@app.put("/user_db/data/v1/update/{user_id}")
def user_update(user_id:int, user:User):
    if user_id in user_db:
        user_db[user_id] = user.dict()
        return {"message":"User updated successfully","user":user_db[user_id]}
    else:
        return {"messgae":"User not found"}

@app.get("/user_db/data/v1/get/")
def get_all_users():
    return user_db

@app.delete("/user_db/data/v1/delete/{user_id}")
def delete_user(user_id:int):
    if(user_id in user_db):
        del user_db[user_id]
        return {"message":"User deleted successfully"}
    else:
        return {"message":"User not found"}

print(user_db)