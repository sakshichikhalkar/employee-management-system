from database.db import db
from datetime import datetime

class Department(db.Model):
    __tablename__="department"
    id=db.Column(db.Integer,primary_key=True)
    dp_name=db.Column(db.String(255),nullable=False)
    createdat=db.Column(db.DateTime,default=datetime.utcnow)
    employee=db.relationship("Employee",back_populates="department")

    def to_dict(self):
     return {
        "id": self.id,
        "name": self.dp_name,
        "createdat": str(self.createdat)
    }