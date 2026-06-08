from app.repositories.i_patient_repository import IPatientRepository
from app.repositories.mysql.my_sql_patient_repository import MySqlPatientRepository
from app.database import db_session
from sqlalchemy.orm import Session
from app.services.patient_service import PatientService



def get_db_session() -> Session:
    return db_session()

def create_patient_repository() -> IPatientRepository:
    return MySqlPatientRepository(session=get_db_session())

def create_patient_service() -> PatientService:
    return PatientService(create_patient_repository())


