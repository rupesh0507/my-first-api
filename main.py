from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return{"message":"Hello, this is my first API"}

@app.get("/about")
def about():
    return{"name":"My Name is Rupesh"}

@app.get("/hello/{name}")
def hello(name:str):
    return {"message":f"Hello , {name}"}

@app.get("/square/{number}")
def square(number:int):
    return {"square":number*number}

@app.get("/add/{a}/{b}")
def add(a:int,b:int):
    return {"result":a+b}