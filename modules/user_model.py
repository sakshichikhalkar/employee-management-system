from database.db import db
from datetime import datetime
class User(db.Model):
    __tablename__="user"
    id=db.Column(db.Integer,primary_key=True,autoincrement=True)
    username=db.Column(db.String(255))
    password=db.Column(db.String(255),unique=True)
    role=db.Column(db.String(255),nullable=False,default="admin")



