from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():                                 #endpoint 1
    return {"message" : "Welcome to the API world"}
@app.get("/health")

def health_check():                         #endpoint 2
    return {"status" : "healthy"}
