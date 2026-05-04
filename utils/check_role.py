from utils.response import error_response

def check_superadmin(role):
    if role!="superadmin":
        return error_response("only superadmin allow",403)
    return None    
