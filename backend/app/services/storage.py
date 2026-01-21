from pathlib import Path
from datetime import datetime

# backend/uploads/
UPLOADS_DIR = Path(__file__).resolve().parents[2] / "uploads"

def save_upload(original_name: str, data: bytes) -> str:
    UPLOADS_DIR.mkdir(parents=True, exist_ok=True)
    safe = original_name.replace("/", "_").replace("\\", "_")
    stamp = datetime.utcnow().strftime("%Y%m%d_%H%M%S_%f")
    path = UPLOADS_DIR / f"{stamp}_{safe}"
    path.write_bytes(data)
    return str(path)
