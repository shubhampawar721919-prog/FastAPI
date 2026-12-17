from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()
#Nesting and collecting 2 pydantic models together in order to validate the post request .
class Adress(BaseModel):
    street: str
    city: str
    state: str
    zip_code: int


class User(BaseModel):
    name: str
    age: int
    height: int
    address: Adress    
#this will link both the classes and validate the data 
@app.post("/Create_User")
def create_user(user: User):
    return {
        "message": "User created successfully",
        "user": user ,
        "adress": Adress
    }