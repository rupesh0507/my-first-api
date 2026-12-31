from fastapi import FastAPI

app=FastAPI()

@app.get("/")
def home():
    return{"message":"Hello, this is my first API"}

@app.get("/about")
def about():
    return{"name":"My Name is Rupesh"}