from datetime import datetime
from app.extensions import db

class QuizSession(db.Model):
    __tablename__ = 'quiz_sessions'

    id = db.Column(db.Integer, primary_key=True)

    correct_answers = db.Column(db.Integer, default=0)
    total_questions = db.Column(db.Integer, nullable=False)
    score = db.Column(db.Integer, default=0)

    started_at = db.Column(db.DateTime, default=datetime.utcnow)
    completed_at = db.Column(db.DateTime, nullable=True)

    user_id = db.Column(
        db.Integer,
        db.ForeignKey('users.id'),
        nullable=False
    )

    deck_id = db.Column(
        db.Integer,
        db.ForeignKey('decks.id'),
        nullable=False
    )

    is_completed = db.Column(db.Boolean, default=False)

    user = db.relationship(
        'User',
        back_populates='quiz_sessions'
    )

    deck = db.relationship(
        'Deck',
        back_populates='quiz_sessions'
    )

    quiz_answers = db.relationship(
        "QuizAnswer",
        back_populates="quiz_session",
        cascade="all, delete-orphan"
    )

    def __repr__(self):
        return f"<QuizSession User: {self.user_id}, Deck: {self.deck_id}, Score: {self.score}>"