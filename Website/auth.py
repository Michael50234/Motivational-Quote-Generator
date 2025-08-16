from flask import Blueprint, render_template, request, flash
from .models import User
from werkzeug.security import generate_password_hash, check_password_hash

auth = Blueprint('auth', __name__)

#auth is the name of the blueprint variable
@auth.route('/login', methods=['Get', 'Post'])
def login():
    #you can pass variables into the template that you can use in it
    return render_template("login.html", boolean=True)

@auth.route('/logout')
def logout():
    return "<p>logout<p>"

@auth.route('/sign-up', methods=['Get', 'Post'])
def sign_up():
    #check if the request is a post request
    if request.method == "POST":
        #the request object contains the info sent with the request
        #request.form is the form information sent with the request
        email = request.form.get('email')
        first_name = request.form.get("firstName")
        password1 = request.form.get("password1")
        password2 = request.form.get("password2")

        #checking if the information is valid
        if len(email) < 4:
            #flash() is used to flash a message to the user
            flash("Email must be greater than 3 characters.", category="error")
        elif len(first_name) < 2:
            flash("Name must be greater than 1 character.", category="error")
        elif password1 != password2:
            flash("Passwords are not identical.", category="error")
        elif len(password1) < 7:
            flash("Password must be at least 7 characters long.", category="error")
        else:
            new_user = User(email=email, first_name=first_name, password=generate_password_hash(password1, method='sha256'))
            db.session.add(new_user)
            db.session.commit()
            flash("Account Created.", category="success")

    return render_template("sign_up.html")

