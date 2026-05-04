from database.db import db
from datetime import datetime

class Employee(db.Model):
  __tablename__="employee"
  id=db.Column(db.Integer,primary_key=True,autoincrement=True)
  name=db.Column(db.String(255),nullable=False)     #NOT NULL/ nullable=false
  email=db.Column(db.String(255),unique=True)
  salary=db.Column(db.String(255))
  createdat=db.Column(db.DateTime,default=datetime.utcnow)
  department_id = db.Column(db.Integer, db.ForeignKey('department.id'),nullable=False) 
  department=db.relationship("Department",back_populates="employee")


  def to_dict(self):
    return {
        "id": self.id,
        "name": self.name,
        "email": self.email,
        "salary": self.salary,
        "department_id": self.department_id,
        "department_name": self.department.dp_name if self.department else None,
        "createdat": str(self.createdat)
    }

  #id,username,password   -user
  #id,name - department


  

