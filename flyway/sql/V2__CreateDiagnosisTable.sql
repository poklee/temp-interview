CREATE TABLE patient_diagnosis (
    patient_id CHAR(11) NOT NULL,
    diagnosis varchar(50) NOT NULL,

    CONSTRAINT patient_diagnosis_patient_id_fk
        FOREIGN KEY (patient_id) 
        REFERENCES patients(patient_id)
        ON DELETE CASCADE
        ON UPDATE CASCADE
);

CREATE INDEX idx_patient_diagnosis_diagnosis ON patient_diagnosis(diagnosis);