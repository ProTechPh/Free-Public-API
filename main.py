from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers import apis
from services.data_loader import DataLoader


@asynccontextmanager
async def lifespan(app: FastAPI):
    data_loader = DataLoader()
    await data_loader.load_data()
    apis.set_data_loader(data_loader)
    yield
    pass


app = FastAPI(
    title="Free Public APIs",
    description="A RESTful API for accessing Free Public APIs data",
    version="1.0.0",
    lifespan=lifespan
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(apis.router)


@app.get("/health")
async def health_check():
    return {"status": "healthy"}


@app.get("/")
async def root():
    return {
        "message": "Free Public APIs API",
        "version": "1.0.0",
        "docs": "/docs",
        "health": "/health"
    }

