from sqlalchemy import create_engine
from sqlalchemy.engine import URL
from sqlalchemy.orm import declarative_base, sessionmaker

url=URL.create(
    drivername = "postgresql",
    username="frutilla_user",
    password="frutilla_secret_pass",
    host="database",
    database="cht_frutilla_db",
    port=5432
)

Base = declarative_base()

engine = create_engine(url)
Session = sessionmaker(bind=engine)
session = Session()