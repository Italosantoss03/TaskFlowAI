import os

from flask import Flask

from .models import db


def create_app(config: dict | None = None) -> Flask:
    app = Flask(__name__)
    base = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    app.config["SQLALCHEMY_DATABASE_URI"] = os.environ.get(
        "DATABASE_URL", "sqlite:///" + os.path.join(base, "data", "taskflow.db").replace("\\", "/"))
    app.config["JSON_AS_ASCII"] = False
    if config:
        app.config.update(config)

    uri = app.config["SQLALCHEMY_DATABASE_URI"]
    if uri.startswith("sqlite:///") and ":memory:" not in uri:
        os.makedirs(os.path.dirname(uri.replace("sqlite:///", "")), exist_ok=True)

    db.init_app(app)
    from .routes import bp
    app.register_blueprint(bp)
    with app.app_context():
        db.create_all()
        if os.environ.get("SEED_DEMO") == "1":
            from .demo_data import seed_if_empty
            seed_if_empty()  # só insere se o banco estiver vazio
    return app
