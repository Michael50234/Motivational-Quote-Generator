from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from os import path
from flask_login import LoginManager

#creating database
db = SQLAlchemy()
DB_NAME = "database.db"

def create_app():
    app = Flask(__name__)
    app.config['SECRET_KEY'] = "jisdakljoij kojiojij"
    #This tells SQLAlchemy which database to use
    relative_path = path.join(path.dirname(__file__), DB_NAME)
    app.config["SQLALCHEMY_DATABASE_URI"] = f'sqlite:///{relative_path}'
    #Connects the database to the app
    db.init_app(app)

    #these must be imported here because the app must be created first and then the blueprints must be attached
    from .views import views
    from .auth import auth

    app.register_blueprint(views, url_prefix="/")
    #prefix is added to the url when accessing the website routes
    app.register_blueprint(auth, url_prefix="/")

    from .models import User, Saved_Quotes
    create_database(app)

    login_manager = LoginManager()
    # tells browser where to redirect user if they are not logged in
    login_manager.login_view = "auth.login"
    # tells browser what app is being used
    login_manager.init_app(app)

    @login_manager.user_loader
    def load_user(id):
        return User.query.get(int(id))

    return app

def create_database(app):
    #create database if it does not already exist
    if not path.exists(path.join(path.dirname(__file__), DB_NAME)):
        with app.app_context():
            db.create_all()
            print('Created Database!')