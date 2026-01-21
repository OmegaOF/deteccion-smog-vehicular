from fastapi import APIRouter, UploadFile, File, HTTPException
from sqlmodel import Session

from app.db.database import engine
from app.db.models import Imagen, Prediccion
from app.services.storage import save_upload
from app.services.inference import predict_smog

router = APIRouter(tags=["predict"])

@router.post("/predict")
async def predict(file: UploadFile = File(...)):
    if not file.content_type or not file.content_type.startswith("image/"):
        raise HTTPException(status_code=400, detail="File must be an image")

    image_bytes = await file.read()
    saved_path = save_upload(file.filename, image_bytes)

    r = predict_smog(image_bytes)

    try:
        with Session(engine) as session:

            # 1️⃣ Guardar imagen
            img = Imagen(
                filename_original=file.filename,
                ruta_archivo=saved_path,
                placa_manual=None,
                usuario_id=None,
            )
            session.add(img)
            session.flush()
            session.refresh(img)

            # 2️⃣ Guardar predicción
            pred = Prediccion(
                imagen_id=img.id,
                clase_predicha=r["label"],
                confianza=float(r["confidence"]),
                p_smog=float(r["p_smog"]),
                observacion=None,
            )
            session.add(pred)

            # 3️⃣ Un solo commit
            session.commit()

            imagen_id = img.id
            prediccion_id = pred.id

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"DB error: {str(e)}")

    # ⚠️ No devolver objetos ORM
    return {
        "filename": file.filename,
        "result": r["label"],
        "confidence": float(r["confidence"]),
        "p_smog": float(r["p_smog"]),
        "db": {
            "imagen_id": imagen_id,
            "prediccion_id": prediccion_id,
        },
        "saved_path": saved_path,
    }
