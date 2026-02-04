from database import db
from flask_login import UserMixin
from datetime import datetime, timezone

class User(db.Model, UserMixin):
  @staticmethod
  def get(user_id):
    return User.query.get(int(user_id))

  id = db.Column(db.Integer, primary_key=True)
  username = db.Column(db.String(20), nullable=False, unique=True)
  password = db.Column(db.String(80), nullable=False)
  created_at = db.Column(db.DateTime, nullable=False, default=lambda: datetime.now(timezone.utc))
  contacts = db.relationship('Contacts', backref='user', lazy=True, cascade='all, delete-orphan')
  messages = db.relationship(
      'Messages',
      backref='author',
      lazy=True,
      cascade='all, delete-orphan',
      foreign_keys='Messages.sender_id'
  )