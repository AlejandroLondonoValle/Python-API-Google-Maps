from fastapi import FastAPI
from .database import engine, Base
from .routers import lugares
from fastapi.middleware.cors import CORSMiddleware
import os

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Mi Mapa Cultural - API",
    description="API RESTful para la gestión de fundaciones culturales y lugares de interés en Medellín. Permite operaciones CRUD, geocodificación y filtrado por ODS.",
    version="1.0.0",
    contact={
        "name": "Equipo de Backend",
        "email": "backend@mimapacultural.com",
    },
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(lugares.router)

@app.get("/")
def root():
    return {"message": "API funcionando. Use /lugares para CRUD"}
