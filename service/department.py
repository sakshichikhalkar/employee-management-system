from database.db import db
from utils.response import error_response, success_response 
from modules.department_model import Department
from utils.validation import department_validation


def create_department(data):
    try:

        error=department_validation(data)
        if error:
          return error_response("Fill the fields in correct way")
    
        
        
        department=Department(dp_name=data["dp_name"],)
                 
                 
        db.session.add(department)
        db.session.commit()

        return success_response("department data")

    except Exception as e:
       return error_response(str(e))


def delete_department(id):
   try:
      department=Department.query.get(id)


      if not department:
         return error_response("department not found",404)
      
      db.session.delete(department)
      db.session.commit()

      return success_response("department deleted successfully")
      
   except Exception as e:
      return error_response(str(e),500)  


def get_department():
   try:
      department=Department.query.all()

      if not department :
         return error_response("department not found",400)
      
      data=[]

      for dep in department:
         data.append(dep.to_dict())

      return success_response("department found successfully",data)
   
   except Exception as e:
      return error_response(str(e), 500)
   

def get_department_by_id(id):
   try:
      department=Department.query.get(id) 

      if not department:
         return error_response("department not found")  
      
      return success_response("department get successfully",department.to_dict(),200)
   except Exception as e:
      return error_response(str(e),500)
      



def update_department(id,data):
   try:
      department=Department.query.get(id)

      if not department:
         return error_response("department not found")
      
      dep_name=data.get("name")
      if not dep_name:
         return error_response("department name is required",400)
      
      department.dp_name=dep_name
      db.session.commit()

      return success_response("department updated successfully",{
         "id":department.id,
         "name":department.dp_name
      })
   
   except Exception as e:
      return error_response(str(e),500)   

      
   
      
     
