from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker


# url syntax
# "DatabaseType + Driver SQLAlchemy should use :// PostgreSQL user : PostgreSQL password @ Server address : Server port / Database name"

# Part	            Meaning
# postgresql	    Database type
# +psycopg	        Driver SQLAlchemy should use
# username	        PostgreSQL user
# password	        PostgreSQL password
# host	            Server address
# port	            Server port
# database	        Database name


db_url = "postgresql+psycopg://postgres:12345678@localhost:5432/learn_fastapi"
engine = create_engine(db_url)
session = sessionmaker(autocommit=False, autoflush= False, bind= engine)