from flask import request
from modules.user_model import User
from database.db import db
from utils.response import error_response,success_response
from flask_restx import Namespace,Resource,fields
from werkzeug.security import generate_password_hash,check_password_hash
from service.auth_service import register_user
from service.auth_service import (login_user, logout_user)



auth_routes=Namespace("Authentication APIs",description="authentications api")
register_user_model=auth_routes.model("Users",{
    "username":fields.String(required=True),
    "password":fields.String(required=True),
    "role":fields.String(required=True)
    })

login_user_model=auth_routes.model("User",{
    "username":fields.String(required=True),
    "password":fields.String(required=True)

})

@auth_routes.route("/register")
class register(Resource):
    @auth_routes.expect(register_user_model)
    def post(self):
        data=request.get_json()
        return register_user(data) 
    

@auth_routes.route("/login")
class login(Resource):
    @auth_routes.expect(login_user_model)
    def post(self):
        data=request.get_json()
        return login_user(data)
              

              
@auth_routes.route("/logout")
class Login(Resource):
    @auth_routes.expect()
    def delete(self):
        return logout_user()  

