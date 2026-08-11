from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

from .base import ModeloBase
from .tarefas import Tarefa
from .usuarios import Usuario

__all__ = ["db", "ModeloBase", "Tarefa", "Usuario"]
