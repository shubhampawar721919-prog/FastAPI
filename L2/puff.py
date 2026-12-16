from fastapi import FastAPI

application = FastAPI()

#Home route 
@application.get("/")
def home ():
    return {"message": "Hello, World! crated with virtual environment"} 


#About route

@application.get("/about")
def about():
    return {"message": "This is the about page"}

#user route
@application.get("/user/{username}")
def users():
    return {"message": f"Hello, {username}!"}