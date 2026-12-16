from fastapi import FastAPI 

app = FastAPI()

@app.post("/Create_User")
#basically accessing the function through the URL but without changing the URL name
#which can only be don through swagger UI
def Create_User (user : dict):
    return {
        "message": "User created successfully",
        "data": user,
        "age": user.get("age")  
    }                   
          
    
#http://127.0.0.1:8000/Create_Usr?name=shub&age=20 if we directly use the URL then we can see the output in the browser but if we use 
# the swagger UI then we can see the output in the swagger UI itself
#but the output will be in the form of JSON format which is a standard format for data exchange between client and server
#The whole point of post is to send data to the server and get a response back from the server but in this case we are not sending 
 #any data to the server but we are just getting the data from the server which is not the purpose of post method
 #the whole idea id not to change the url itself in order to get the post request 




@app.post("/Create_User")
#They are different routes dont confue them
def Create_User (user : dict):
    return {
        "message": "User created successfully",
        "data": user,
        "age": user.get("age")  
    }
#Also its app.post rememebr not app.get theya re different and used for different purposes