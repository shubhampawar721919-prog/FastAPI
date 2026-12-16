
from fastapi import FastAPI
from pydantic import BaseModel

#Generally a class for user is created 

class User(BaseModel):
    name: str
    age: int
    height :int



app = FastAPI()
@app.post("/Create_User")
#rather then using dictionary in order to validate the post request we use the class which we created
#  above and then we can use the class as a parameter in the function and then we can access the data from the class 
# and then we can return the data in the response

def Create_User (user : User):
    return {
        "message": "User created successfully",
        "data": user,
        "age": user.get("age"),
        "height": user.get("height")
    }

#{
 # "detail": [
  #  {
   #   "type": "json_invalid",
    #  "loc": [
     #   "body",
      #  31
      #,
#      "msg": "JSON decode error",
 #     "input": {},
  #    "ctx": {
   #     "error": "Expecting value"
    #  }
  #  }
  #]
#}**
#As the above error shows that the post request is not valid because we are not sending any data to the server
#  but we are just getting the data from the server which is not the purpose of post method