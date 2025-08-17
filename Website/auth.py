from flask import Blueprint, render_template, request, flash, redirect, url_for
from .models import User
from werkzeug.security import generate_password_hash, check_password_hash
from . import db
from flask_login import login_user, login_required, logout_user, current_user

auth = Blueprint('auth', __name__)

#auth is the name of the blueprint variable
@auth.route('/login', methods=['Get', 'Post'])
def login():
    if request.method == "POST":
        email = request.form.get("email")
        password = request.form.get("password")

        user = User.query.filter_by(email=email).first()
        if user:
            if check_password_hash(user.password, password):
                flash("Log in successful.", category="success")
                login_user(user, remember=True)
                return redirect(url_for('views.home'))
            else:
                flash("Password and username do not match", category="error")
        else:
            flash("Email does not exist", category="error")

    #you can pass variables into the template that you can use in it
    return render_template("login.html", user=current_user)

@auth.route('/logout')
#decorator makes it so that logout() does not work unless user is logged in (ie. function will not run unless user is logged in)
@login_required
def logout():
    logout_user()
    return redirect(url_for('auth.login'))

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
            if not(User.query.filter_by(email=email).first()):
                #creates new user
                new_user = User(email=email, first_name=first_name, password=generate_password_hash(password1, method='pbkdf2:sha256'))
                #saves user to database
                db.session.add(new_user)
                db.session.commit()
                flash("Account Created.", category="success")
                login_user(new_user, remember=True)
                # redirct user to home page
                return redirect(url_for('views.home'))
            else:
                flash("Email already exists", category="error")
    return render_template("sign_up.html", user=current_user)

