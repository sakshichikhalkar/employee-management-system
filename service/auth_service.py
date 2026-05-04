from database.db import db
from utils.response import error_response, success_response
from modules.user_model import User
from werkzeug.security import generate_password_hash, check_password_hash
from flask import session

def register_user(data):
    existing_user=User.query.filter_by(username=data["username"]).first()

    if existing_user:
        return error_response("username alreday exist",400)
    
    role=data.get("role","admin")

    if role not in["admin","superadmin"]:
        return error_response("invalid role",400)
    user=User(username=data["username"],password=generate_password_hash(data["password"]),role=role)
    db.session.add(user)
    db.session.commit()
    return success_response("user registered successfully ",{},201)


def login_user(data):
    username=data.get("username")
    password=data.get("password")

    user=User.query.filter_by(username=username).first()
    if user and check_password_hash(user.password,password):
        session["user_id"]=user.id
        session["user_role"]=user.role

        return success_response("login successfully",{"id":user.id,
                                                      "username":user.username,
                                                      "role":user.role},200)
    return error_response("invalid username and password")


def logout_user():
    session.pop("username",None)
    session.pop("password",None)

    return success_response("logout sucessfully",{})
