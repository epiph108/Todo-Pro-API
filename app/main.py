from fastapi import FastAPI
app = FastAPI(title="Todo Pro API")

@app.get("/")
async def home():
  return {"Message" : "Todo Pro API is running."}