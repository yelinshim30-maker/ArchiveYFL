from pathlib import Path
import os

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
UPLOADS = DATA / "uploads"
EXPORTS = DATA / "exports"
STATIC = ROOT / "static"
DB_PATH = DATA / "yfl_archive.db"
MAX_UPLOAD_BYTES = int(os.getenv("YFL_MAX_UPLOAD_MB", "20")) * 1024 * 1024
SECRET_KEY = os.getenv("YFL_SECRET_KEY", "development-only-change-before-production")
ADMIN_USERNAME = os.getenv("YFL_ADMIN_USERNAME", "admin")
ADMIN_PASSWORD = os.getenv("YFL_ADMIN_PASSWORD", "change-me")

for folder in (DATA, UPLOADS, EXPORTS):
    folder.mkdir(parents=True, exist_ok=True)
