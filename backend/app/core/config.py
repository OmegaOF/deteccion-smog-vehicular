import os

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "mysql+pymysql://root:Smog2026%21@localhost:3306/smog_db",
)
