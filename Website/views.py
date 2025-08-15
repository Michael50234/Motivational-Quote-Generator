from flask import Blueprint, render_template
#Blueprint - a file that has many routes in it

#the name of the blueprint does not matter (used internally)
views = Blueprint('views', __name__)

#this function will run whenever you use this url path to access this route
@views.route('/')
def home():
    #this is used to render the html template
    return render_template("home.html")

