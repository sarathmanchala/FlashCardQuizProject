from flask import Flask
from flask_login import login_required

from .config import *
from .extensions import db, bcrypt, login_manager, migrate, jwt
from dotenv import load_dotenv
load_dotenv()



def create_app():
    app = Flask(__name__)
    app.config.from_object(DevConfig)
    from app.models import User, Deck, FlashCard, QuizSession, QuizAnswer
    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)
    jwt.init_app(app)
    bcrypt.init_app(app)

    login_manager.login_view = 'auth.login'

    from app.blueprints.auth import auth_bp
    from app.blueprints.quiz import quiz_bp
    from app.blueprints.cards import cards_bp
    from app.blueprints.analytics import analytics_bp

    app.register_blueprint(auth_bp, url_prefix='/api/auth')
    app.register_blueprint(quiz_bp, url_prefix='/api/quiz')
    app.register_blueprint(cards_bp, url_prefix='/api/cards')
    app.register_blueprint(analytics_bp, url_prefix='/api/analytics')


    @app.route('/')
    @login_required
    def index():
        return 'Hello, World!'

    return app

