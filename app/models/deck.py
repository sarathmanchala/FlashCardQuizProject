from datetime import datetime
from app.extensions import db

class Deck(db.Model):
    __tablename__ = 'decks'
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text, nullable=False)
    topic = db.Column(db.String(100), nullable=False)
    is_public = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    flashcards = db.relationship("FlashCard", back_populates="deck", cascade="all, delete-orphan")
    quiz_sessions = db.relationship(
        "QuizSession",
        back_populates="deck",
        cascade="all, delete-orphan"
    )


    def __repr__(self):
        return f"<Deck {self.title}>"
