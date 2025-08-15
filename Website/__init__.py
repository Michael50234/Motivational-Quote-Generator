from flask import Flask

def create_app():
    app = Flask(__name__)
    app.config['SECRET_KEY'] = "jisdakljoij kojiojij"

    #these must be imported here because the app must be created first and then the blueprints must be attached
    from .views import views
    from .auth import auth

    app.register_blueprint(views, url_prefix="/")
    #prefix is added to the url when accessing the website routes
    app.register_blueprint(auth, url_prefix="/")

    return app