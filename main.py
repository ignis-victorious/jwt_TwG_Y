# 
#  Import LIBRARIES
from fastapi import FastAPI
#  Import FILES
# 
#  _______________________


app = FastAPI()

@app.get("/")
def main():
    return {"message": "Hello World"}
