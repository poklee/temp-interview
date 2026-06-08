import React from 'react'

function PatientTable({ patients }) {
    return (
        <table className='data-table'>
        <thead>
          <tr>
            <th>Patient ID</th>
            <th>First Name</th>
            <th>Last Name</th>
            <th>Gender</th>
            <th>Address</th>
            <th>State</th>
            <th>Zip</th>
            <th>Phone</th>
            <th>Diagnosis</th>
            <th>Genes</th>
          </tr>
        </thead>
        <tbody>
          {patients.length === 0 ? (
            <tr>
              <td colSpan="10">No patients found. Fill out the form above to search.</td>
            </tr>
          ) : (
            patients.map((patient, index) => (
              <tr key={patient.patient_id || index}>
                <td>{patient.patient_id}</td>
                <td>{patient.first_name}</td>
                <td>{patient.last_name}</td>
                <td>{patient.gender}</td>
                <td>{patient.street_address}</td>
                <td>{patient.state}</td>
                <td>{patient.zip_code}</td>
                <td>{patient.phone}</td>
                <td>{patient.diagnosis.join(',')}</td>
                <td>{patient.genes.join(',')}</td>
              </tr>
            ))
          )}
        </tbody>
      </table>
    )
}

export default PatientTable