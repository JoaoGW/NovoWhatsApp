from database import db
from datetime import datetime, timezone

class Contacts(db.Model):
  id = db.Column(db.Integer, primary_key=True)
  user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
  name = db.Column(db.String(30), nullable=False)
  number = db.Column(db.String(12), nullable=False)
  created_at = db.Column(db.DateTime, nullable=False, default=lambda: datetime.now(timezone.utc))
  messages = db.relationship('Messages', backref='contact', lazy=True, cascade='all, delete-orphan')
