from database.db import db
from utils.response import error_response, success_response
from modules.attendance_model import Attendance
from modules.emp_model import Employee
from utils.validation import validation
from utils.check_role import check_superadmin
from flask import request
from datetime import date, datetime


def check_in_employess(data):
    try:
        employee_id = data.get("employee_id")

        if not employee_id:
            return error_response("employee id is required",400)
        
        today = date.today()

        existing = Attendance.query.filter_by(
            employee_id=employee_id,
            attendance_date=today

        ).first()

        if existing:
            return error_response("already checked in",400)
        
        attendance = Attendance(
            employee_id=employee_id,
            attendance_date=today,
            check_in=datetime.now(),
            status="present"
        )

        db.session.add(attendance)
        db.session.commit()

        return success_response("check in successfully",
                                {
                                    "employee_id":employee_id,
                                    "check_in":str(attendance.check_in)
                                },200)
    
    except Exception as e:
        return error_response(str(e),500)
    





def check_out_employee(data):
    try:
        employee_id = data.get("employee_id")  

        if not employee_id:
            return error_response("employee id is required",400)

        today = date.today() 

        attendance = Attendance.query.filter_by(
            employee_id=employee_id,
            attendance_date=today
        ).first()

        if not attendance:
            return error_response("no check in",400)
        
        if attendance.check_out:
            return error_response("already checked_out",400)
        
        attendance.check_out = datetime.now()             #check_in and check_out are post APIS, we are going to create with it, hence we send
                                                        #...............data hence we used data which means data goes in JSON format
        attendance.status = "completed"
                                                        #while get today attendance is get api, we are asking something to it, hence we say 
        db.session.commit()                             #give attendance of id=5

        return success_response("employee checked out sucessfully",
                                {
                                    "employee_id":employee_id,
                                    "check_out":str(attendance.check_out)

                                },
                                200)
    
    except Exception as e:
        return error_response(str(e),500)




def get_today_attendance(employee_id):
    try:

        today = date.today()

        attendance = Attendance.query.filter_by(
            employee_id=employee_id,
            attendance_date=today

        ).first()
        
        if not attendance:
          return error_response("todays attendance not found",400)
        
        return success_response("today's attendance found",
                                {
                                    "employee_id": attendance.employee_id,
                                    "date":str(attendance.attendance_date),
                                    "check_IN":str(attendance.check_in),
                                    "check_OUT":str(attendance.check_out) if attendance.check_out else None,
                                    "status":attendance.status

                                   },200)
    
    except Exception as e:
        return error_response(str(e),500)
    
    

def get_attendance_history(employee_id):
    try:
        page = request.args.get("page",1,type=int)
        limit = request.args.get("limit",10,type=int)

        offset = (page-1)*limit

        query = Attendance.query.filter_by(employee_id=employee_id)

        total = query.count()

        records = query.offset(offset).limit(limit).all()

        data =[]

        for att in records:
            data.append(
                {
                    "id":att.id,
                    "date":str(att.attendance_date),
                    "check_in":str(att.check_in),
                    "check_out":str(att.check_out) if att.check_out else None,
                    "status":att.status
                }
            )

        return success_response(
            "attendance response successfully",
            {
                "page":page,
                "limit":limit,
                "total":total,
                "data":data
            },200
        )    
    
    except Exception as e:
        return error_response(str(e),500)




def get_attendance_by_date_range(employee_id):
    try:
        page = request.args.get("page",1,type=int)
        limit = request.args.get("limit",10,type=int)

        offset = (page-1)*limit

        start_date=request.args.get("start_date")
        end_date=request.args.get("end_date")

        if not start_date or not end_date:
            return error_response("Enter the start date and end date",400)
        
        start_date = datetime.strptime(start_date,"%Y-%m-%d").date()
        end_date = datetime.strptime(end_date,"%Y-%m-%d").date()

        query = Attendance.query.filter(
            Attendance.employee_id == employee_id,
            Attendance.attendance_date >= start_date,
            Attendance.attendance_date <= end_date
        )

        total = query.count()
        
        records = query.offset(offset).limit(limit).all()


        if not records:
            return error_response("attendance not found for this range",404)
        
        data=[]

        for att in records:
            data.append(
            
                {

                    "id":att.id,
                    "date":str(att.attendance_date),
                    "check_in":str(att.check_in),
                    "check_out":str(att.check_out),
                    "status":att.status
                                                }
            )


        return success_response(
            "attendance get successfully",
            {
                "page":page,
                "limit":limit,
                "total":total,
                "data":data
            },
            200
        )    

    except Exception as e:
        return error_response(str(e),500)

def get_today_all_attendance():
    try:
        today = date.today()
        total_employees = Employee.query.count()
        checked_in = Attendance.query.filter_by(attendance_date=today).count()
        checked_out = Attendance.query.filter(
            Attendance.attendance_date == today,
            Attendance.check_out != None
        ).count()
        absent = total_employees - checked_in

        return success_response("today's attendance summary", {
            "total": total_employees,
            "checked_in": checked_in,
            "checked_out": checked_out,
            "absent": absent
        }, 200)

    except Exception as e:
        return error_response(str(e), 500)