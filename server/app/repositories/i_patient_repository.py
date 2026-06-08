from abc import abstractmethod, ABC
from app.models.patient import Patient

class IPatientRepository(ABC):
    @abstractmethod
    def get_by_filter(
            self,
            first_name: str | None = None,
            last_name: str | None = None,
            state: str | None = None,
        ) -> list[Patient]:
        pass
    
    def about(self):
        return "Test"