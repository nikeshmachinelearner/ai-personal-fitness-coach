from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return{
        # "message": "AI Personal Fitness Coach"
        "project": "AI Personal Fitness Coach",
        "version": "0.1"
    }

