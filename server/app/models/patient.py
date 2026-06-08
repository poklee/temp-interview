from dataclasses import dataclass, field


@dataclass
class Patient:
    """
    Future improvements, make state and gender enum
    """
    patient_id: str
    first_name: str
    last_name: str
    gender: str
    street_address: str
    city: str
    state: str
    zip_code: str
    phone: str
    
    genes: list[str] = field(default_factory=lambda: list[str]())
    diagnosis: list[str] = field(default_factory=lambda: list[str]())