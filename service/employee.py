from database.db import db
from utils.response import error_response, success_response 
from modules.emp_model import Employee
from modules.department_model import Department
from utils.validation import validation
from utils.check_role import check_superadmin
from flask import request



def create_employee(data):
    try:

        error=validation(data)
        if error:
          return error_response("Fill the fields in correct way")
    
        dept=Department.query.filter_by(id=data["department_id"]).first()

        if not dept:
         return error_response("department not found",404)    

        
        employee=Employee(name=data["name"],
                 email=data["email"],
                 salary=data["salary"],
                 department_id=dept.id
                 )
        db.session.add(employee)
        db.session.commit()

        return success_response("employee data")

    except Exception as e:
       return error_response(str(e))



def delete_employee(id):
   try:
      employee=Employee.query.get(id)


      if not employee:
        return error_response("employee not found",404)

      db.session.delete(employee)
      db.session.commit()

      return success_response("employee deleted successfully")
   
   except Exception as e:
      db.session.rollback()
      return error_response(str(e),500)
   


       
def get_employee(id):
   try:

      employee=Employee.query.get(id)


      if not employee:
        return error_response("employee not found",404)

      
      
      return success_response(
         "employe fetched successfully",
         employee.to_dict(),200)
   
   except Exception as e:
      db.session.rollback()
      return error_response(str(e),500)
   


   
def get_allemployee():
   try:
      page = request.args.get("page",1,type=int)
      limit = request.args.get("limit",10,type=int)

      offset = (page-1) * limit  

      employee=Employee.query.offset(offset).limit(limit).all()
      total = Employee.query.count()


      if not employee:
        return error_response("employee not found",404)

      return success_response(
         "employees fetched successfully",
         {
            "page":page,
            "limit":limit,
            "total":total,
            "data":[emp.to_dict() for emp in employee]
         }
         
         ,200)
   
   except Exception as e:
      db.session.rollback()
      return error_response(str(e),500)
   




def get_employee_by_depid(id):
    try:

        page = request.args.get("page",1,type=int)
        limit = request.args.get("limit",10,type=int)

        offset = (page-1)*limit

        query = Employee.query.filter_by(department_id=id)
        employees = query.offset(offset).limit(limit).all()


        total = query.count()

        if not employees:
            return error_response("No employees found for this department", 404)

        result = []
        for emp in employees:
            result.append({
                "id": emp.id,
                "name": emp.name,
                "email": emp.email,
                "salary": emp.salary,
                "department_id": emp.department_id
            })

        return success_response(
           "employee fetched successfullly",
           {
              "page":page,
              "limit":limit,
              "total":total,
              "data":result
              
           },
           200)

    except Exception as e:
        return error_response(str(e), 500)


def update_employee(id, data):
    try:
        #Get employee
        employee = Employee.query.get(id)
        if not employee:
            return error_response("employee not found", 404)

        #Update fields only if provided
        if "name" in data:
            employee.name = data["name"]

        if "email" in data:
            employee.email = data["email"]

        if "salary" in data:
            employee.salary = data["salary"]

        #Update department (if given)
        if "department_id" in data:
            dept = Department.query.filter_by(id=data["department_id"]).first()
            if not dept:
                return error_response("department not found", 404)
            employee.department_id = dept.id

        db.session.commit()

        return success_response("employee updated successfully")

    except Exception as e:
        db.session.rollback()
        return error_response(str(e), 500)
    

def get_employee_by_salary_range(min_salary,max_salary):
   try:
      
      page = request.args.get("page",1,type=int)
      limit = request.args.get("limit",10,type=int)

      offset = (page-1)*limit


      query=Employee.query.filter(
      Employee.salary >= min_salary,
      Employee.salary <= max_salary
       )
      
      employees=query.offset(offset).limit(limit).all()
      total = query.count()


      result=[]
      for emp in employees:
       result.append({
      
         "id":emp.id,
         "name":emp.name,
         "salary":emp.salary
       })

  

      return success_response("employee fetched successfully",
                              {
                                 "page":page,
                                 "limit":limit,
                                 "total":total,
                                 "data":result
                              },
                              200)
   
   except Exception as e:
      
      return error_response(str(e),500)
      