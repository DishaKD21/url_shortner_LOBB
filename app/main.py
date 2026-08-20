from fastapi import FastAPI
from sqlalchemy import text
from app.database import engine
from app.routes import router
from app.database import Base, engine
from app import models

app = FastAPI(title="URL Shortener API")

Base.metadata.create_all(bind=engine)

app.include_router(router)

@app.get("/")
def root():
    return {"message": "URL Shortener API is running"}


@app.get("/health")
def health_check():
    with engine.connect() as connection:
        connection.execute(text("SELECT 1"))

    return {"status": "database connected"}
