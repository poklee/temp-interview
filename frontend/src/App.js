import React, { useState } from 'react';
import PatientTable from './PatientTable'

function App() {
  // 1. Manage form state
  const [formData, setFormData] = useState({
    first_name: '',
    last_name: '',
    state: '',
    genes: '', // Will split this by commas before sending
    diagnosis: ''
  });

  // 2. Manage API response and loading states
  const [patients, setPatients] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  // Handle text input changes
  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData((prev) => ({ ...prev, [name]: value }));
  };

  // 3. Handle Form Submission & API Fetching
  const handleSearch = async (e) => {
    e.preventDefault();
    setLoading(true);
    setError(null);

    try {
      // Build query string parameters dynamically
      const params = new URLSearchParams();
      
      if (formData.first_name) params.append('first_name', formData.first_name);
      if (formData.last_name) params.append('last_name', formData.last_name);
      if (formData.state) params.append('state', formData.state);
      
      // Handle array data for genes (e.g., "BRCA1, TP53" -> append 'genes' multiple times)
      if (formData.genes) {
        formData.genes.split(',')
          .map(g => g.trim())
          .filter(g => g !== '')
          .forEach(gene => params.append('genes', gene));
      }

      if (formData.diagnosis) {
        formData.diagnosis.split(',')
          .map(d => d.trim())
          .filter(d => d !== '')
          .forEach(diagnosis => params.append('diagnosis', diagnosis));
      }

      // Replace with your actual backend server URL if different
      // Should make url a config instead of hard code
      const response = await fetch(`http://127.0.0.1:8000/api/data?${params.toString()}`);
      
      if (!response.ok) {
        throw new Error('Network response was not ok');
      }

      const data = await response.json();
      setPatients(data);
    } catch (err) {
      setError(err.message || 'Something went wrong fetching data');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div>
      <h2>Patient Search Portal</h2>
      
      {/* --- SEARCH FORM --- */}
      <form onSubmit={handleSearch} className='data-form'>
        
        <label>First Name</label>
        <input type="text" name="first_name" value={formData.first_name} onChange={handleChange} placeholder="Paul" />
        
        <label>Last Name</label>
        <input type="text" name="last_name" value={formData.last_name} onChange={handleChange} placeholder="Ferentz" />

        <label>State</label>
        <input type="text" name="state" value={formData.state} onChange={handleChange} placeholder="e.g. CA" />

        <label>Diagnosis (comma separated)</label>
        <input type="text" name="diagnosis" value={formData.diagnosis} onChange={handleChange} placeholder="lung, skin"d />

        <label>Genes (comma separated)</label>
        <input type="text" name="genes" value={formData.genes} onChange={handleChange} placeholder="ABC, XYZ"/>

        <button type="submit" disabled={loading}>
          {loading ? 'Searching...' : 'Search Patients'}
        </button>
      </form>

      {/* --- STATUS NOTIFICATIONS --- */}
      {error && <div style={{ color: 'red', marginBottom: '20px' }}><strong>Error:</strong> {error}</div>}

      {/* --- RESULTS TABLE --- */}
      <h3>Results ({patients.length})</h3>
      <PatientTable patients={patients} />
    </div>
  );
}

export default App;