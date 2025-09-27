from fastapi import FastAPI

app = FastAPI()


@app.get("/square/")
def square(number: int):
    return {"result": number*number}
