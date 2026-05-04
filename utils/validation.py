def validation(data):
    if not data.get("name"):        
        return "user name is required"
    if not data.get("email"):       
        return "user email is required"
    if not data.get("salary"):   
        return "user salary is required"
    if not data.get("department_id"): 
        return "department name is required"
    return None  

def department_validation(data):
    if not data.get("dp_name"):
        return "department name is required"
    return None