from flask import Blueprint, flash, redirect, render_template, request, session, url_for
from sqlalchemy import func
from werkzeug.security import check_password_hash, generate_password_hash

from models import Usuario, db

auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/registro", methods=["GET", "POST"])
def registro():
    if request.method == "POST":
        nome = request.form.get("nome", "").strip()
        email = request.form.get("email", "").strip().lower()
        senha = request.form.get("senha", "")

        if not nome or not email or not senha:
            flash("Preencha todos os campos.")
            return render_template("registro.html")

        if Usuario.query.filter(func.lower(Usuario.email) == email).first():
            flash("Este e-mail já está cadastrado.")
            return render_template("registro.html")

        novo = Usuario(
            nome=nome,
            email=email,
            senha=generate_password_hash(senha),
        )
        db.session.add(novo)
        db.session.commit()

        flash("Cadastro realizado com sucesso! Faça seu login.")
        return redirect(url_for("auth.login"))

    return render_template("registro.html")


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        nome = request.form.get("nome", "").strip()
        senha = request.form.get("senha", "")

        user = Usuario.query.filter(
            func.lower(Usuario.nome) == nome.lower()
        ).first()

        if user and check_password_hash(user.senha, senha):
            session.clear()
            session["usuario_id"] = user.id
            return redirect(url_for("dashboard.index"))

        flash("Nome de usuário ou senha incorretos.")

    return render_template("login.html")


@auth_bp.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("auth.login"))
