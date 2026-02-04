from database import db
from datetime import datetime, timezone

class Messages(db.Model):
  id = db.Column(db.Integer, nullable=False, primary_key=True)
  user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
  contact_id = db.Column(db.Integer, db.ForeignKey('contacts.id'), nullable=False)
  sender_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
  text = db.Column(db.String(500), nullable=False)
  timestamp = db.Column(db.DateTime, nullable=False, default=lambda: datetime.now(timezone.utc))