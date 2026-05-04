from datetime import datetime, date

def success_response(msg,data=None,status_code=200):
    return {"status":"success","msg":msg,"data":data,"time":str(datetime.now())},status_code

def error_response(msg,status_code=400,error_code=None):
    return{"status":"error","msg":msg,"error_code": error_code if error_code else "api_error"},status_code