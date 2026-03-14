from fastapi import FastAPI


app = FastAPI(title="Data Pipeline Engine")

@app.get("/")
def health():
    return {"status": "ok"}