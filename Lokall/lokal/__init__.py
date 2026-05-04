from flask import Flask, session
from flask_migrate import Migrate
from flask_login import LoginManager
from flask_bcrypt import Bcrypt
from flask_wtf.csrf import CSRFProtect
from lokal.config import Config
from lokal.models import db, User
from lokal.utils import localize_price, get_current_currency, get_exchange_rate

bcrypt = Bcrypt()
login_manager = LoginManager()
csrf = CSRFProtect()
migrate = Migrate()


@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))


def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    db.init_app(app)
    bcrypt.init_app(app)
    login_manager.init_app(app)
    csrf.init_app(app)
    migrate.init_app(app, db)

    login_manager.login_view = 'auth.login'
    login_manager.login_message = 'Please log in to access this page.'

    from lokal.routes.main_routes import main_bp
    from lokal.routes.auth_routes import auth_bp
    from lokal.routes.product_routes import product_bp

    app.register_blueprint(main_bp)
    app.register_blueprint(auth_bp, url_prefix='/auth')
    app.register_blueprint(product_bp, url_prefix='/product')

    @app.context_processor
    def inject_currency():
        return {
            'current_currency': get_current_currency(),
            'exchange_rate': get_exchange_rate()
        }

    @app.template_filter('localize_price')
    def localize_price_filter(price_usd):
        if price_usd is None:
            return "N/A"
        formatted, curr = localize_price(price_usd)
        return f"{formatted} {curr}"

    return app