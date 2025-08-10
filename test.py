from fastapi import FastAPI
from pydantic import BaseModel, field_validator
from typing import Any

app = FastAPI()

@app.get("/add")
def add(a:int,b:int):
    return a+b

class substractmodel(BaseModel):
    a:int
    b:int

@app.post("/substract")
def sub(model:substractmodel):
    return model.a-model.b

class multiplymodel(BaseModel):
    a:Any
    b:Any

    @field_validator("a","b")
    @classmethod
    def check_integer(cls,v):
        if not isinstance(v,int):
            raise ValueError("Both 'a' and 'b' must be integer!")
        return v


@app.post("/multiply")
def multiply(model:multiplymodel):
    result = model.a*model.b
    return result



#print(add(3,4))