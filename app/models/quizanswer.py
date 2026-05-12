from app.extensions import db

class QuizAnswer(db.Model):
    __tablename__ = 'quiz_answers'

    id = db.Column(db.Integer, primary_key=True)

    flashcard_id = db.Column(
        db.Integer,
        db.ForeignKey('flashcards.id'),
        nullable=False
    )

    quiz_session_id = db.Column(
        db.Integer,
        db.ForeignKey('quiz_sessions.id'),
        nullable=False
    )

    correct_answer = db.Column(db.Text, nullable=False)
    user_answer = db.Column(db.Text, nullable=False)

    is_correct = db.Column(db.Boolean, default=False)

    quiz_session = db.relationship(
        'QuizSession',
        back_populates='quiz_answers'
    )

    flashcard = db.relationship(
        "FlashCard",
        back_populates="quiz_answers"
    )

    def __repr__(self):
        return f"<QuizAnswer Flashcard: {self.flashcard_id}, QuizSession: {self.quiz_session_id}, Correct: {self.is_correct}>"