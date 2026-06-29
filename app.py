from flask import Flask
from config import Config
from extensions import db, bcrypt, login_manager


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    app.secret_key = app.config["SECRET_KEY"]
    db.init_app(app)
    bcrypt.init_app(app)
    login_manager.init_app(app)

    from routes.auth import auth
    app.register_blueprint(auth)

    with app.app_context():
        from models.user import User
        db.create_all()

    return app


app = create_app()

if __name__ == "__main__":
    app.run(debug=True)