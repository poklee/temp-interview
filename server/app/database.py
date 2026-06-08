from sqlalchemy import create_engine
from sqlalchemy.orm import scoped_session, sessionmaker
from flask import Blueprint
from flask.blueprints import BlueprintSetupState
import os

DB_USER = os.getenv("DB_USER")
DB_PASS = os.getenv("DB_PASS")
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = os.getenv("DB_PORT", "3306")
DB_SCHEMA = os.getenv("DB_SCHEMA", "bvari_db");

DATABASE_URL = f"mysql+pymysql://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_SCHEMA}"

engine = create_engine(DATABASE_URL, pool_size=10, pool_recycle=3600)

# scoped_session ensures that every thread/request gets its own isolated Session
db_session = scoped_session(sessionmaker(autocommit=False, autoflush=False, bind=engine))

# 1. Create a blueprint specifically for managing data lifecycle
db_bp = Blueprint('db_lifecycle', __name__)

# 2. Use the blueprint teardown decorator
@db_bp.record
def register_teardown(state:BlueprintSetupState) -> None:
    def shutdown_session(exception: BaseException | None = None) -> None:
        print("Teardown session if exists")
        db_session.remove()

    state.app.teardown_appcontext(shutdown_session)