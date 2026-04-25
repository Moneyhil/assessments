from fastapi import FastAPI
app = FastAPI()
@app.get("/")
def home():
    return{"message":"hello "}


@app.get("/hello/{name}")
def say_hello(name:str):
    return{"greeting":f"Hello{name}"}

@app.get("/add")
def add(a: int, b:int):
    return{"sum":a+b}
@app.get("/square")
def square(a: int):
    return{"square":a**a}