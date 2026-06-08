CREATE TABLE patient_genes (
    patient_id CHAR(11) NOT NULL,
    genes CHAR(3) NOT NULL,

    CONSTRAINT patient_genes_patient_id_fk
        FOREIGN KEY (patient_id) 
        REFERENCES patients(patient_id)
        ON DELETE CASCADE
        ON UPDATE CASCADE
);

CREATE INDEX idx_patient_genes_genes ON patient_genes(genes);