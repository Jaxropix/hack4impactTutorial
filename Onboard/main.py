from fastapi import FastAPI
from controllers.EventController import router as event_router

app = FastAPI(title="BackendRoadmap API")

app.include_router(event_router)

@app.get("/health")
async def health():
    return {"status": "ok"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)