from app.repositories.i_patient_repository import IPatientRepository
from app.models.patient import Patient

class PatientService:
    patient_repo: IPatientRepository

    def __init__(self, patient_repo: IPatientRepository):
        self.patient_repo = patient_repo


    def search(
            self, 
            first_name: str | None,
            last_name: str | None,
            state: str | None,
            dignosis: list[str],
            genes: list[str]
    ) -> list[Patient]:
        return self.patient_repo.get_by_filter(
            first_name=first_name, 
            last_name=last_name,
            state = state,
            diagnosis = dignosis,
            genes = genes)