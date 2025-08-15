from flask import Blueprint
#Blueprint - a file that has many routes in it

#the name of the blueprint does not matter (used internally)
views = Blueprint('views', __name__)

#this function will run whenever you use this url path to access this route
@views.route('/home')
def home():
    return "<h1>Test</h1>"

