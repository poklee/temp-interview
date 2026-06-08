
from app.repositories.i_patient_repository import IPatientRepository
from app.models.patient import Patient
from sqlalchemy.orm import Session
from sqlalchemy import select, text, literal_column
from collections import defaultdict


class MySqlPatientRepository(IPatientRepository):

    def __init__(self, session: Session):
        self.session = session


    def get_diagnosis_by_patient_ids(self, patient_ids: list[str]) -> dict[str, list[str]]:
        stmt = (
            select(text("patient_id"), text("diagnosis"))
            .select_from(text("patient_diagnosis"))
            .where(literal_column("patient_id").in_(patient_ids))
        )

        results = self.session.execute(stmt)
        map: dict[str, list[str]] = defaultdict(list)

        for row in results:
            map[row.patient_id].append(row.diagnosis)

        return map
    

    def get_genes_by_patient_ids(self, patient_ids: list[str]) -> dict[str, list[str]]:
        stmt = (
            select(text("patient_id"), text("genes"))
            .select_from(text("patient_genes"))
            .where(literal_column("patient_id").in_(patient_ids))
        )

        results = self.session.execute(stmt)
        map: dict[str, list[str]] = defaultdict(list)

        for row in results:
            map[row.patient_id].append(row.genes)

        return map

    def populate_genes(self, patients: list[Patient]) -> list[Patient]:
        patient_ids: list[str] = []
        for patient in patients:
            patient_ids.append(patient.patient_id)

        map = self.get_genes_by_patient_ids(patient_ids)
        for patient in patients:
            genes = map[patient.patient_id]
            patient.genes = genes

        return patients;

    def populate_diagnosis(self, patients: list[Patient]) -> list[Patient]:
        patient_ids: list[str] = []
        for patient in patients:
            patient_ids.append(patient.patient_id)

        map = self.get_diagnosis_by_patient_ids(patient_ids)
        for patient in patients:
            diagnosis = map[patient.patient_id]
            patient.diagnosis = diagnosis

        return patients;


    def get_by_filter(
        self,
        first_name: str | None = None,
        last_name: str | None = None,
        state: str | None = None,
        diagnosis: list[str] = [],
        genes: list[str] = []
    ) -> list[Patient]:
        """
        Find all patients using the given search parameters
        
        select distinct(p.patient_id) from patients p 
        left outer join patient_genes g on p.patient_id = g.patient_id
        left outer join patient_diagnosis d on p.patient_id = g.patient_id
        where p.first_name = "first"
        and p.last_name = "last"
        and p.state = "state"
        and g.genes = "genes"
        and d.diagnosis = "diagnosis"
        limit 200
        """

        print(f"first_name={first_name}")
        print(f"last_name={last_name}")
        print(f"state={state}")
        print(f"diagnosis={diagnosis}")
        print(f"genes={genes}")

        stmt = select(text("distinct p.patient_id"))
        stmt = (
            stmt.select_from(text("patients p"))
            .join(text("patient_genes g"), text("p.patient_id = g.patient_id"), isouter=True)
            .join(text("patient_diagnosis d"), text("p.patient_id = d.patient_id"), isouter=True)
        )

        if first_name != None:
            stmt = stmt.where(text("first_name LIKE :first_name")).params(first_name=first_name)

        if last_name != None:
            stmt = stmt.where(text("last_name LIKE :last_name")).params(last_name=last_name)

        if state != None:
            stmt = stmt.where(text("state LIKE :state")).params(state=state)

        if len(genes) > 0:
            stmt = stmt.where(text("genes in :genes")).params(genes=genes)

        if len(diagnosis) > 0:
            stmt = stmt.where(text("diagnosis in :diagnosis")).params(diagnosis=diagnosis)

        results = self.session.execute(stmt)
        patient_ids:list[str] = []
        for row in results:
            patient_ids.append(row.patient_id)
            
        return self.get_by_ids(patient_ids)

    def get_by_ids(
        self,
        patient_ids: list[str]
    ) -> list[Patient]:
        patients_list: list[Patient] = []
        if len(patient_ids) == 0:
            return patients_list

        stmt = select(text("*")).select_from(text("patients"))
        stmt = stmt.where(text("patient_id in :patient_ids")).params(patient_ids=patient_ids)
        results = self.session.execute(stmt)

        for row in results:
            patient = Patient(
                patient_id=row.patient_id,
                first_name=row.first_name,
                last_name=row.last_name,
                gender=row.gender,
                street_address=row.street_address,
                city=row.city,
                state=row.state,
                zip_code=row.zip_code,
                phone=row.phone)
            patients_list.append(patient)

        patients_list = self.populate_genes(patients_list)
        patients_list = self.populate_diagnosis(patients_list)
        return patients_list
    