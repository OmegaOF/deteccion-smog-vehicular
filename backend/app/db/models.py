from __future__ import annotations

from datetime import datetime
from typing import Optional

from sqlmodel import SQLModel, Field


class Usuario(SQLModel, table=True):
    __tablename__ = "usuarios"

    id: Optional[int] = Field(default=None, primary_key=True)
    nombre: str
    email: str = Field(index=True, unique=True)
    password_hash: str
    creado_en: datetime = Field(default_factory=datetime.utcnow)


class Imagen(SQLModel, table=True):
    __tablename__ = "imagenes"

    id: Optional[int] = Field(default=None, primary_key=True)
    filename_original: str
    ruta_archivo: str
    placa_manual: Optional[str] = None
    fecha_subida: datetime = Field(default_factory=datetime.utcnow)

    usuario_id: Optional[int] = Field(default=None, foreign_key="usuarios.id", index=True)


class Prediccion(SQLModel, table=True):
    __tablename__ = "predicciones"

    id: Optional[int] = Field(default=None, primary_key=True)

    imagen_id: int = Field(foreign_key="imagenes.id", unique=True, index=True)

    clase_predicha: str  # "smog" / "no_smog"
    confianza: float
    p_smog: float
    fecha_prediccion: datetime = Field(default_factory=datetime.utcnow)
    observacion: Optional[str] = None
