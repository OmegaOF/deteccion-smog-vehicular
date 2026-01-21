from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from sqlmodel import Session, select

from app.db.database import engine
from app.db.models import Usuario
from app.core.security import hash_password, verify_password, create_access_token

router = APIRouter(prefix="/auth", tags=["auth"])

class RegisterIn(BaseModel):
    nombre: str
    email: str
    password: str

class LoginIn(BaseModel):
    email: str
    password: str

@router.post("/register")
def register(data: RegisterIn):
    with Session(engine) as session:
        exists = session.exec(select(Usuario).where(Usuario.email == data.email)).first()
        if exists:
            raise HTTPException(status_code=400, detail="Email ya registrado")

        u = Usuario(
            nombre=data.nombre,
            email=data.email,
            password_hash=hash_password(data.password),
        )
        session.add(u)
        session.commit()
        session.refresh(u)
        return {"id": u.id, "email": u.email}

@router.post("/login")
def login(data: LoginIn):
    with Session(engine) as session:
        u = session.exec(select(Usuario).where(Usuario.email == data.email)).first()
        if not u or not verify_password(data.password, u.password_hash):
            raise HTTPException(status_code=401, detail="Credenciales inválidas")

        token = create_access_token(subject=str(u.id))
        return {"access_token": token, "token_type": "bearer"}
