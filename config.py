import os 
from dotenv import load_dotenv 
load_dotenv() 


class config:
    db_user=os.getenv("user")
    db_host=os.getenv("host")
    db_password=os.getenv("password")
    db_database=os.getenv("database")
    db_port=os.getenv("port")


    SQLALCHEMY_DATABASE_URI=(f"mysql+pymysql://{db_user}:{db_password}@{db_host}:{db_port}/{db_database}")

    SQLALCHEMY_TRACK_MODIFICATIONS=False

   
