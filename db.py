from sqlalchemy.ext.asyncio import  AsyncSession, async_sessionmaker, create_async_engine
from sqlalchemy.orm import DeclarativeBase


db_url = "postgresql+asyncpg://myuser:mypassword@localhost:5432/mydatabase"


engine = create_async_engine(db_url, echo=True) # echo is used to print the SQL Statements

Session_local = async_sessionmaker(engine,
                                   class_=AsyncSession,
                                   expire_on_commit=False) 

# expire_on_commit=False matters a lot in async. 
# By default, committing marks attributes stale, 
# so touching bookmark.title afterwards triggers a lazy reload — which in async raises MissingGreenlet. 
# Since you'll be returning objects to FastAPI after committing, you want this off.

class Base(DeclarativeBase):
    pass