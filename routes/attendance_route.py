from flask import request
from flask_restx import Namespace,fields,Resource
from utils.role_required import role_defined
from service.attendance import (check_in_employess, check_out_employee, get_today_attendance,get_attendance_history,get_attendance_by_date_range,get_today_all_attendance)
from flask import session
from flask_restx import reqparse


attendance_routes=Namespace("Attendance APIs",description="Api")

attendance_model = attendance_routes.model("AttendanceCheckIn", {
    "employee_id": fields.Integer(required=True, description="Employee ID")
})


page_parser=reqparse.RequestParser()
page_parser.add_argument("page",type=int,required=True,default=1)
page_parser.add_argument("limit",type=int,required=True,default=10)

date_parser=reqparse.RequestParser()
date_parser.add_argument("start_date",type=str,required=True,help="YYYY-MM-DD")
date_parser.add_argument("end_date",type=str,required=True,help="YYYY-MM-DD")

@attendance_routes.route("/checkIN")
class CheckIN(Resource):
    @attendance_routes.expect(attendance_model)
    @role_defined(["superadmin","admin"])
    def post(self):
        data = request.get_json()
        return check_in_employess(data)
    

@attendance_routes.route("/CheckOUT") 
class checkOUT(Resource):
    @attendance_routes.expect(attendance_model)
    @role_defined(["superadmin","admin"])
    def put(self):
        data = request.get_json()
        return check_out_employee(data)
    

@attendance_routes.route("/today/attendance/<int:employee_id>")  
class Attendance_today(Resource):
    # @attendance_routes.route.expect()
    @role_defined(["superadmin","admin"])
    def get(self,employee_id) :
        return get_today_attendance(employee_id) 
    

@attendance_routes.route("/get_attendance_history/<int:employee_id>")
class AttendanceHistory(Resource):
    @attendance_routes.expect(page_parser)
    @role_defined(["superadmin","admin"])
    def get(self,employee_id):
        return get_attendance_history(employee_id)   
    

@attendance_routes.route("/get_attendance_by_date_range/<int:employee_id>")
class AttendanceByDateRange(Resource):
    @attendance_routes.expect(page_parser,date_parser)
    @role_defined(["superadmin","admin"])
    def get(self,employee_id):
        return get_attendance_by_date_range(employee_id)   
    

@attendance_routes.route("/today/all")
class TodayAllAttendance(Resource):
    @role_defined(["superadmin","admin"])
    def get(self):
        return get_today_all_attendance()