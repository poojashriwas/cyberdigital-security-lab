import os
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR.parent / "instance_data"
DATA_DIR.mkdir(exist_ok=True)
DATABASE_PATH = Path(
    os.environ.get(
        "PHOTO_FORENSICS_DB",
        str(DATA_DIR / "photo_forensics.db"),
    )
)
DATABASE_PATH.parent.mkdir(parents=True, exist_ok=True)


class Config:
    SECRET_KEY = os.environ.get("PHOTO_FORENSICS_SECRET_KEY") or os.urandom(32)
    SQLALCHEMY_DATABASE_URI = (
        "sqlite:///" + str(DATABASE_PATH)
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False