from flask import Flask
from flask_login import LoginManager
from flask_migrate import Migrate 
from flask_sqlalchemy import SQLAlchemy
from config import Config



db = SQLAlchemy()
migrate = Migrate()


def create_app(class_config=Config):
    app=Flask(__name__)
    app.config.from_object(class_config)
    migrate.init_app(app, db)
    db.init_app(app)

    #login manager
    login_manager = LoginManager()
    login_manager.login_view="auth.login"
    login_manager.init_app(app)

    from .models import User

    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))
    
    from .auth import auth
    from  .routes import bp
    app.register_blueprint(auth)
    app.register_blueprint(bp)

    return app 

