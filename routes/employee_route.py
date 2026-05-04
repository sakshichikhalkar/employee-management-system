from flask import request
from flask_restx import Namespace,Resource,fields
from service.employee import (create_employee,get_allemployee , get_employee ,get_employee_by_depid, delete_employee, update_employee, get_employee_by_salary_range)
from utils.role_required import role_defined
from flask_restx import reqparse

employee_routes=Namespace("Employee APIs",description="employee Api")
employee_model=employee_routes.model("Employee",{
    "name":fields.String(required=True,description="name"),
    "email":fields.String(required=True,decription="email"),
    "salary":fields.String(required=True,description="salary"),
    "department_id":fields.String(required=True,description="department name")
   })


page_parser=reqparse.RequestParser()
page_parser.add_argument("page",type=int,required=True,default=1)
page_parser.add_argument("limit",type=int,required=True,default=10)


@employee_routes.route("/add_emp")
class Employee(Resource):
    @employee_routes.expect(employee_model)
    @role_defined(["admin","superadmin"])
    def post(self):
        data=request.get_json()
        return create_employee(data)



@employee_routes.route("/del_emp/<int:id>")
class Employee(Resource):  
    @employee_routes.expect()
    @role_defined(["superadmin"])
    def delete(self,id):
        return delete_employee(id)

    
   
@employee_routes.route("/get_emp/<int:id>")
class Employee(Resource):
    @employee_routes.expect()
    @role_defined(["admin","superadmin"])
    def get(self,id):
        return get_employee(id)
    

  

@employee_routes.route("/get_allemp")
class Employee(Resource):
    @employee_routes.expect(page_parser)
    @role_defined(["admin","superadmin"])
    def get(self):
        return get_allemployee()
    


@employee_routes.route("/get_empbydep_id/<int:id>")
class Employee(Resource):
    @employee_routes.expect(page_parser)
    @role_defined(["admin","superadmin"])
    def get(self,id):
        return get_employee_by_depid(id)


@employee_routes.route("/update_emp/<int:id>")
class Employee(Resource):
    @employee_routes.expect(employee_model)
    @role_defined(["superadmin"])
    def put(self,id):
        data=request.get_json()
        return update_employee(id,data)
    


parser=reqparse.RequestParser()
parser.add_argument("min",type=float,required=True)
parser.add_argument("max",type=float,required=True)


@employee_routes.route("/get_emp_by_salary")
class EmployeeSalarybyRange(Resource):
    @employee_routes.expect(parser,page_parser)
    @role_defined(["superadmin"])
    def get(self):

        args= parser.parse_args()
        min_salary = args["min"]
        max_salary = args["max"]


        return get_employee_by_salary_range(min_salary,max_salary)