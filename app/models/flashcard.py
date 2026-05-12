from app.extensions import db

class FlashCard(db.Model):
    __tablename__ = 'flashcards'

    id = db.Column(db.Integer, primary_key=True)

    question = db.Column(db.Text, nullable=False)
    answer = db.Column(db.Text, nullable=False)

    deck_id = db.Column(
        db.Integer,
        db.ForeignKey('decks.id'),
        nullable=False
    )

    deck = db.relationship(
        "Deck",
        back_populates="flashcards"
    )

    quiz_answers = db.relationship(
        "QuizAnswer",
        back_populates="flashcard",
        cascade="all, delete-orphan"
    )

    difficulty = db.Column(db.String(20), default="easy")
    topic_tag = db.Column(db.String(100))

    def __repr__(self):
        return f"<Flashcard {self.question}>"