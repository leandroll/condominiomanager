from flask import Flask
from .extensions import db, login_manager
from .config import Config

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    db.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = "auth.login"
    login_manager.login_message = "Faça login para acessar o sistema."
    login_manager.login_message_category = "warning"

    from .auth.routes import auth_bp
    from .dashboard.routes import dashboard_bp
    from .units.routes import units_bp
    from .residents.routes import residents_bp
    from .fees.routes import fees_bp
    from .occurrences.routes import occurrences_bp
    from .visitors.routes import visitors_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(dashboard_bp)
    app.register_blueprint(units_bp)
    app.register_blueprint(residents_bp)
    app.register_blueprint(fees_bp)
    app.register_blueprint(occurrences_bp)
    app.register_blueprint(visitors_bp)

    with app.app_context():
        db.create_all()
        from .services import ensure_admin_user
        ensure_admin_user()

    return app
