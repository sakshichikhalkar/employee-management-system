from utils.response import error_response
from functools import wraps
from flask import session


def role_defined(allowrole):
    def decorator(func):
        @wraps(func)
           
        def wrapper(*args,**kwargs):
            role=session.get("user_role")

            if not role:
                return error_response("unauthorized error login",401)
            
            if role not in allowrole:
                return error_response("access denied",403)
            
            return func(*args,**kwargs)
        return wrapper
    return decorator






