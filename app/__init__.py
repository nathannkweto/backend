from flask import Flask
from app.config import DevelopmentConfig
from app.extensions import db, migrate, jwt, ma, mail

def create_app(config_class=DevelopmentConfig):
    app = Flask(__name__)
    app.config.from_object(config_class)

    # Initialize Extensions
    db.init_app(app)
    migrate.init_app(app, db)
    jwt.init_app(app)
    ma.init_app(app)
    mail.init_app(app) # <--- Add this line

    # Register Blueprints
    from app.api.auth import auth_bp
    from app.api.people import people_bp
    from app.api.curriculum import curriculum_bp
    from app.api.results import results_bp
    from app.api.finance import finance_bp
    from app.api.dashboard import dashboard_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(people_bp)
    app.register_blueprint(curriculum_bp)
    app.register_blueprint(results_bp)
    app.register_blueprint(finance_bp)
    app.register_blueprint(dashboard_bp)

    return app