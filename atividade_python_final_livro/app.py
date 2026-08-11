import os

from flask import Flask, redirect, session, url_for

from models import db


def criar_app():
    app = Flask(__name__, template_folder="templates", static_folder="static")
    app.config["SECRET_KEY"] = os.getenv("SECRET_KEY", "chave-local-do-projeto")

    caminho_db = os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "painel_controle.db"
    )
    app.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{caminho_db}"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    db.init_app(app)

    with app.app_context():
        db.create_all()

    from controllers.auth import auth_bp
    from controllers.dashboard import dashboard_bp
    from controllers.tarefas import tarefas_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(dashboard_bp)
    app.register_blueprint(tarefas_bp)

    @app.route("/")
    def root():
        if session.get("usuario_id"):
            return redirect(url_for("dashboard.index"))
        return redirect(url_for("auth.login"))

    return app


app = criar_app()


if __name__ == "__main__":
    app.run(debug=True)
