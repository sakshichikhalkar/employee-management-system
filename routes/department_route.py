from flask import request
from flask_restx import Namespace,Resource,fields
from service.department import create_department
from service.department import (delete_department, get_department,get_department_by_id, update_department)
from utils.role_required import role_defined


department_routes=Namespace("Department APIs",description="department Api")
department_model=department_routes.model("Department",{
    "dp_name":fields.String(required=True,description="dp_name"),
    

   })

department_model_update=department_routes.model("Department",{
    "name":fields.String(required=True,description="department name to be update")
})





@department_routes.route("/add_dep")
class Department(Resource):
    @department_routes.expect(department_model)
    def post(self):
        data=request.get_json()
        return create_department(data) 
    

@department_routes.route("/del_dep/<int:id>")
class Department(Resource):
    @department_routes.expect()
    def delete(self,id):
        return delete_department(id)  

@department_routes.route("/get_dep")
class Department(Resource):
    @department_routes.expect()
    @role_defined(["superadmin","admin"])
    def get(self):
        return get_department() 
    

@department_routes.route("/get_dep_by_id/<int:id>")   
class DepartmentByID(Resource):
    def get(self,id):
        return get_department_by_id(id) 


@department_routes.route("/update_dep/<int:id>")
class Department(Resource):
    @department_routes.expect(department_model_update)
    @role_defined(["superadmin"])
    def put(self,id):
        data=request.get_json()
        return update_department(id,data)
