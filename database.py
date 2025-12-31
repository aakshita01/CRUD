import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

#load the env file
load_dotenv()

#Hardcoding
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_HOST = os.getenv("DB_HOST")
DB_NAME = os.getenv("DB_NAME")

DATABASE_URL = f"mysql+mysqlconnector://DB_USER:DB_PASSWORD@DB_HOST/DB_NAME"

engine = create_engine(DATABASE_URL, echo = True)

SessionLocal = sessionmaker(autocommit = False, autoflush = False, bind = engine)

base = declarative_base()