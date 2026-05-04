from flask import Flask
from flask_restx import Api
from config import config
from database.db import db
from modules.emp_model import Employee
from modules.user_model import User
from modules.department_model import Department
from modules.attendance_model import Attendance
from routes.auth_route import auth_routes
from routes.employee_route import employee_routes
from routes.department_route import department_routes
from routes.attendance_route import attendance_routes


app=Flask(__name__)

app.config.from_object(config)
app.secret_key="myproject123_securekey"

db.init_app(app)

with app.app_context():
 db.create_all()

api=Api(app,title="Employee Management API",description="A simple Employee Management API build with flask",
        doc="/swagger")

api.add_namespace(auth_routes)

api.add_namespace(employee_routes)

api.add_namespace(department_routes)

api.add_namespace(attendance_routes)
















if __name__=="__main__":
 app.run(debug=True,port=5001)

