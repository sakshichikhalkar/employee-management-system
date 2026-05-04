from database.db import db
from datetime import date

class Attendance(db.Model):
    __tablename__="attendance"
    id = db.Column(db.Integer, primary_key=True,autoincrement=True)
    employee_id = db.Column(db.Integer,db.ForeignKey("employee.id"),nullable=False)
    attendance_date = db.Column(db.Date,nullable=False,default=date.today)
    check_in = db.Column(db.DateTime)
    check_out = db.Column(db.DateTime)
    status = db.Column(db.String(20))