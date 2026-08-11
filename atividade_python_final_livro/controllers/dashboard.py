from flask import Blueprint, jsonify, redirect, render_template, session, url_for
import requests

from models import Tarefa, Usuario, db

dashboard_bp = Blueprint("dashboard", __name__)


@dashboard_bp.route("/dashboard")
def index():
    usuario_id = session.get("usuario_id")
    if not usuario_id:
        return redirect(url_for("auth.login"))

    user = db.session.get(Usuario, usuario_id)
    if user is None:
        session.pop("usuario_id", None)
        return redirect(url_for("auth.login"))

    frase = "Mantenha o foco e organize o seu dia!"

    try:
        resposta = requests.get("https://api.adviceslip.com/advice", timeout=3)
        resposta.raise_for_status()
        frase = resposta.json().get("slip", {}).get("advice", frase)
    except (requests.RequestException, ValueError, TypeError):
        pass

    return render_template("dashboard.html", user=user, frase=frase)


@dashboard_bp.route("/api/tarefas/<status>")
def api_filtrar_tarefas(status):
    usuario_id = session.get("usuario_id")
    if not usuario_id:
        return jsonify({"erro": "Não autorizado"}), 401

    consulta = Tarefa.query.filter_by(usuario_id=usuario_id)
    if status != "todas":
        consulta = consulta.filter_by(status=status)

    tarefas = consulta.order_by(Tarefa.id.desc()).all()

    return jsonify([
        {
            "id": tarefa.id,
            "titulo": tarefa.titulo,
            "descricao": tarefa.descricao,
            "status": tarefa.status,
        }
        for tarefa in tarefas
    ])


@dashboard_bp.route("/api/progresso-tarefas")
def api_progresso_tarefas():
    usuario_id = session.get("usuario_id")
    if not usuario_id:
        return jsonify({"erro": "Não autorizado"}), 401

    status_lista = ["Pendente", "Em andamento", "Concluída"]
    valores = [
        Tarefa.query.filter_by(usuario_id=usuario_id, status=status).count()
        for status in status_lista
    ]

    return jsonify({"labels": status_lista, "valores": valores})


@dashboard_bp.route("/dashboard/progresso")
def progresso_visual():
    usuario_id = session.get("usuario_id")
    if not usuario_id:
        return redirect(url_for("auth.login"))

    user = db.session.get(Usuario, usuario_id)
    if user is None:
        session.pop("usuario_id", None)
        return redirect(url_for("auth.login"))

    return render_template("progresso.html", user=user)
