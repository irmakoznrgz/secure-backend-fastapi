from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Specify the name of the database and where it will be located (the sudoku.db file will be in the project folder).
SQLALCHEMY_DATABASE_URL = "sqlite:///./sudoku.db"

# Building the database engine.
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})

# Need to open a "session" each time we want to communicate with the database.
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# The base class used for creating tables
Base = declarative_base()