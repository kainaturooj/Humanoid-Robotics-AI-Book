from fastapi import FastAPI
from .api import health, modules, chapters

app = FastAPI(title="Physical AI & Humanoid Robotics API", version="1.0.0")

# Include API routers
app.include_router(health.router, prefix="/api/v1", tags=["health"])
app.include_router(modules.router, prefix="/api/v1", tags=["modules"])
app.include_router(chapters.router, prefix="/api/v1", tags=["chapters"])

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)