import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.pool import StaticPool
from sqlalchemy.orm import sessionmaker
from app.database import Base, get_db
from main import app

engine_teste = create_engine("sqlite:///:memory:", connect_args={"check_same_thread": False}, poolclass=StaticPool)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine_teste)


def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()

@pytest.fixture()
def client():
    Base.metadata.create_all(bind=engine_teste)
    app.dependency_overrides[get_db] = override_get_db


    with TestClient(app) as c:
        yield c
    
    
    app.dependency_overrides.clear()
    Base.metadata.drop_all(bind=engine_teste)

@pytest.fixture()
def heards_admin():
    return {"x-user-role": "admin"}

@pytest.fixture()
def heards_leitor():
    return {"x-user-role": "leitor"}
