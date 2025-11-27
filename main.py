from contextlib import asynccontextmanager
from fastapi import FastAPI
from config import DEBUG, HOST, PORT
from database import engine
from admin import setup_admin
from routers import leads_router, operators_router, sources_router, contacts_router

@asynccontextmanager
async def lifespan(app: FastAPI):
    yield
    await engine.dispose()

app = FastAPI(
    title="Lead Distribution System",
    description="Система распределения лидов между операторами",
    version="0.1.0",
    lifespan=lifespan,
    debug=DEBUG,
    docs_url="/docs" if DEBUG else None,
    redoc_url="/redoc" if DEBUG else None
)

setup_admin(app, engine)

app.include_router(leads_router)
app.include_router(operators_router)
app.include_router(sources_router)
app.include_router(contacts_router)

@app.get("/")
async def root():
    return {"message": "Lead Distribution System API"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host=HOST,
        port=PORT,
        reload=DEBUG
    )