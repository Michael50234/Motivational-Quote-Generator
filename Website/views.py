from flask import Blurprint
#Blueprint - a file that has many routes in it

views = Blueprint('views', __name__)

#function will run whenever you use this url route
@views.route('/home')
def home():
    return "<h1>Test</h1>"

