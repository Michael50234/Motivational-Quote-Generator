from flask import Blueprint

auth = Blueprint('auth', __name__)

#auth is the name of the blueprint variable
@auth.route('/login')
def login():
    return "<p>login<p>"

@auth.route('/logout')
def logout():
    return "<p>logout<p>"

@auth.route('/sign-up')
def sign_up():
    return "<p>Sign Up<p>"
