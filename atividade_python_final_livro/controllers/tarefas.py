from flask import Blueprint, flash, redirect, render_template, request, session, url_for

from models import Tarefa, db

tarefas_bp = Blueprint("tarefas", __name__)

STATUS_VALIDOS = {"Pendente", "Em andamento", "Concluída"}


def usuario_logado():
    return session.get("usuario_id")


@tarefas_bp.route("/nova", methods=["GET", "POST"])
def nova():
    usuario_id = usuario_logado()
    if not usuario_id:
        return redirect(url_for("auth.login"))

    if request.method == "POST":
        titulo = request.form.get("titulo", "").strip()
        descricao = request.form.get("descricao", "").strip()
        status = request.form.get("status", "Pendente")

        if not titulo or not descricao:
            flash("Título e descrição são obrigatórios.")
            return render_template(
                "tarefas/nova_tarefa.html",
                titulo=titulo,
                descricao=descricao,
                status=status,
            )

        if status not in STATUS_VALIDOS:
            flash("Status inválido.")
            return render_template(
                "tarefas/nova_tarefa.html",
                titulo=titulo,
                descricao=descricao,
                status="Pendente",
            )

        tarefa = Tarefa(
            titulo=titulo,
            descricao=descricao,
            status=status,
            usuario_id=usuario_id,
        )
        db.session.add(tarefa)
        db.session.commit()
        flash("Tarefa criada com sucesso!")
        return redirect(url_for("dashboard.index"))

    return render_template("tarefas/nova_tarefa.html")


@tarefas_bp.route("/editar/<int:id>", methods=["GET", "POST"])
def editar(id):
    usuario_id = usuario_logado()
    if not usuario_id:
        return redirect(url_for("auth.login"))

    tarefa = db.session.get(Tarefa, id)
    if tarefa is None:
        flash("Tarefa não encontrada.")
        return redirect(url_for("dashboard.index"))

    if tarefa.usuario_id != usuario_id:
        flash("Você não pode editar esta tarefa.")
        return redirect(url_for("dashboard.index"))

    if request.method == "POST":
        titulo = request.form.get("titulo", "").strip()
        descricao = request.form.get("descricao", "").strip()
        status = request.form.get("status", "Pendente")

        if not titulo or not descricao:
            flash("Título e descrição são obrigatórios.")
            return render_template(
                "tarefas/editar_tarefa.html",
                tarefa=tarefa,
            )

        if status not in STATUS_VALIDOS:
            flash("Status inválido.")
            return render_template(
                "tarefas/editar_tarefa.html",
                tarefa=tarefa,
            )

        tarefa.titulo = titulo
        tarefa.descricao = descricao
        tarefa.status = status
        db.session.commit()
        flash("Tarefa atualizada com sucesso!")
        return redirect(url_for("dashboard.index"))

    return render_template("tarefas/editar_tarefa.html", tarefa=tarefa)


@tarefas_bp.route("/excluir/<int:id>", methods=["POST"])
def excluir(id):
    usuario_id = usuario_logado()
    if not usuario_id:
        return redirect(url_for("auth.login"))

    tarefa = db.session.get(Tarefa, id)
    if tarefa is None:
        flash("Tarefa não encontrada.")
        return redirect(url_for("dashboard.index"))

    if tarefa.usuario_id != usuario_id:
        flash("Você não pode excluir esta tarefa.")
        return redirect(url_for("dashboard.index"))

    db.session.delete(tarefa)
    db.session.commit()
    flash("Tarefa excluída com sucesso!")
    return redirect(url_for("dashboard.index"))
