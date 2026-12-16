from fastapi import FastAPI
application = FastAPI()
@application.get("/")
def home ():
    return {"message": "Hello, World! crated with virtual environment"} 
    