from flask import Blueprint, render_template, request, flash, jsonify
from flask_login import login_user, login_required, logout_user, current_user
from . import db
from .models import Saved_Quote
import json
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
            #creates quote object and saves it to the database
            quote = Saved_Quote(data=quote, user_id=current_user.id)
            db.session.add(quote)
            db.session.commit()
    #this is used to render the html template
    return render_template("home.html", user=current_user)

@views.route('/delete-quote', methods=['POST'])
def delete_quote():
    #loads the json data as a python dict
    quote = json.loads(request.data)
    quoteID = quote['quoteID']
    #gets quote with the quoteID from the database
    quote = Saved_Quote.query.get(quoteID)
    if quote:
        # This checks that the quote is the current users quote before deleting
        if quote.user_id == current_user.id:
            db.session.delete(quote)
            db.session.commit()

    return jsonify({})

