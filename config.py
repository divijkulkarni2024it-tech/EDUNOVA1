import os
from datetime import timedelta
from dotenv import load_dotenv

load_dotenv()

class Config:
    # ── MySQL — point to your existing wd_project_db ──────────────────────────
    SQLALCHEMY_DATABASE_URI = os.getenv(
        "DATABASE_URL",
        "mysql+pymysql://root:aryanv_2005/11/14@localhost:3306/wd_project_db"
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SQLALCHEMY_ECHO = False   # Set True to print SQL queries while debugging
'''
    # ── Sessions ───────────────────────────────────────────────────────────────
    SECRET_KEY = os.getenv("SECRET_KEY", "change-me-in-production")
    PERMANENT_SESSION_LIFETIME = timedelta(days=7)

    # ── Anthropic (only needed if chatbot is used) ─────────────────────────────
    ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY", "")
'''