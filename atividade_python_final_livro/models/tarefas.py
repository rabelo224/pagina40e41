from . import db
from .base import ModeloBase


class Tarefa(ModeloBase):
    __tablename__ = "tarefas"

    titulo = db.Column(db.String(120), nullable=False)
    descricao = db.Column(db.String(255), nullable=False)
    status = db.Column(db.String(50), default="Pendente", nullable=False)
    usuario_id = db.Column(db.Integer, db.ForeignKey("usuarios.id"), nullable=False)

    usuario = db.relationship("Usuario", back_populates="tarefas")
