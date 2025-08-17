from flask import Blueprint, render_template, request, flash
from flask_login import login_user, login_required, logout_user, current_user
from . import db
from .models import Saved_Quote
#Blueprint - a file that has many routes in it

#the name of the blueprint does not matter (used internally)
views = Blueprint('views', __name__)

#this function will run whenever you use this url path to access this route
@views.route('/', methods=["GET", "POST"])
#decorator makes it so that you cannot get to the home page unless you are logged in
@login_required
def home():
    if request.method == "POST":
        quote = request.form.get('quote')

        if len(quote) < 1:
            flash("Quote is too short.", category="error")
        else:
            quote = Saved_Quote(data=quote, user_id=current_user.id)
            db.session.add(quote)
            db.session.commit()
    #this is used to render the html template
    return render_template("home.html", user=current_user)

