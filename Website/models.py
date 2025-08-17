from . import db
from flask_login import UserMixin
from sqlalchemy.sql import func

#model for saving quotes in database
class Saved_Quotes(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    data = db.Column(db.String(10000))
    date = db.Column(db.DateTime(timezone=True), default=func.now())
    #creates a relationship between note and user that created it
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'))

#model for storing user data in database
class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(150), unique=True)
    password = db.Column(db.String(150))
    first_name = db.Column(db.String(150))
    #create a relationship between a user and all their notes
    #everytime we create a note add the note id into this
    notes = db.relationship('Saved_Quotes')

