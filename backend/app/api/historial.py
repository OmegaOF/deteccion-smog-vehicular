from fastapi import APIRouter, Query, HTTPException
from sqlmodel import Session, select
from datetime import datetime
from typing import Optional
from pathlib import Path

from app.db.database import engine
from app.db.models import Imagen, Prediccion

router = APIRouter(
    prefix="/predicciones",
    tags=["historial"]
)


@router.get("/")
def listar_predicciones(
    clase: Optional[str] = Query(None, description="smog | no_smog"),
    desde: Optional[str] = Query(None, description="YYYY-MM-DD"),
    hasta: Optional[str] = Query(None, description="YYYY-MM-DD"),
):
    try:
        with Session(engine) as session:

            # 🔹 Query base (JOIN tipado)
            stmt = (
                select(Prediccion, Imagen)
                .join(Imagen, Imagen.id == Prediccion.imagen_id)
            )

            # 🔹 Filtro por clase
            if clase:
                if clase not in ("smog", "no_smog"):
                    raise HTTPException(
                        status_code=400,
                        detail="clase debe ser: smog o no_smog"
                    )
                stmt = stmt.where(Prediccion.clase_predicha == clase)

            # 🔹 Filtro por fechas
            if desde:
                try:
                    dt_desde = datetime.fromisoformat(desde)
                except ValueError:
                    raise HTTPException(
                        status_code=400,
                        detail="Formato inválido para 'desde'. Use YYYY-MM-DD"
                    )
                stmt = stmt.where(Prediccion.fecha_prediccion >= dt_desde)

            if hasta:
                try:
                    dt_hasta = datetime.fromisoformat(hasta)
                except ValueError:
                    raise HTTPException(
                        status_code=400,
                        detail="Formato inválido para 'hasta'. Use YYYY-MM-DD"
                    )
                stmt = stmt.where(Prediccion.fecha_prediccion <= dt_hasta)

            # 🔹 Orden más reciente primero
            stmt = stmt.order_by(Prediccion.fecha_prediccion.desc())

            rows = session.exec(stmt).all()

            # 🔹 Serialización segura (sin backslashes en f-strings)
            result = []

            for pred, img in rows:
                # Obtener solo el nombre real del archivo
                filename_on_disk = Path(img.ruta_archivo).name

                image_url = f"http://127.0.0.1:8000/uploads/{filename_on_disk}"

                result.append(
                    {
                        "prediccion_id": pred.id,
                        "clase": pred.clase_predicha,
                        "confianza": pred.confianza,
                        "p_smog": pred.p_smog,
                        "fecha": pred.fecha_prediccion,
                        "filename": img.filename_original,
                        "ruta": img.ruta_archivo,
                        "image_url": image_url,
                    }
                )

            return result

    except HTTPException:
        raise

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"DB error: {str(e)}")
