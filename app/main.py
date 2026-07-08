from fastapi import FastAPI

server = FastAPI()

@server.get("/")
def home():
    return {
        "message":"Hello"
    }
@server.get("/about-us")
def About():
    return{
        "data":"this is the home page"
    }

# dynamic URL
@server.get("/users/{user_id}")
def get_user(user_id:int):
    return{
        "user":user_id
    }