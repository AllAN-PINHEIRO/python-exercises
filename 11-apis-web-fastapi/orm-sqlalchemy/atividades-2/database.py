from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker


engine = create_engine("sqlite:///lojaAula2.db", echo=True)

SessionLocal = sessionmaker(bind=engine)
