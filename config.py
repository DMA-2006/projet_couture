import os
BASE_DIR=os.path.abspath(os.path.dirname(__file__))
class Config :
    SQLALCHEMY_DATABASE_URI ="postgresql://flask2:dma123@localhost/flask_db"

    SQLALCHEMY_TRACK_MODIFICATIONS = False

    SECRET_KEY = "monsecret"
    UPLOAD_FOLDER=os.path.join(BASE_DIR,"app/static/upload")
    MAX_CONTENT_LENGH= 5*1024*1024 #5MO