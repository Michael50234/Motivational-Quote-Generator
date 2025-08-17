from flask import Blueprint, render_template
from flask_login import login_user, login_required, logout_user, current_user
#Blueprint - a file that has many routes in it

#the name of the blueprint does not matter (used internally)
views = Blueprint('views', __name__)

#this function will run whenever you use this url path to access this route
@views.route('/')
#decorator makes it so that you cannot get to the home page unless you are logged in
@login_required
def home():
    #this is used to render the html template
    return render_template("home.html")

