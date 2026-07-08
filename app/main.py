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
# Query parameter + optional + default values
@server.get("/user")
def get_user_name(name: str = None):
    print("name", name)
    return{
        "user": name
    }
# muliple query parameters
@server.get("/item")
def get_user_name(name: str = None , price : int=0):
    print("name", name)
    return{
        "user": name,
        "price":price
    }