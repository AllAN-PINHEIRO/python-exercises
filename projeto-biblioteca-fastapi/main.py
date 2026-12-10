from fastapi import FastAPI
from app.database import engine, Base
from app import models
from app.routers import autores, leitores,livros,emprestimos

Base.metadata.create_all(bind=engine)

app = FastAPI(title="API Biblioteca", version="1.0.0")

app.include_router(autores.route)
app.include_router(leitores.route)
app.include_router(livros.route)
app.include_router(emprestimos.route)