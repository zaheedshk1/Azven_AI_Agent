import { useState, useEffect } from 'react';

const HistoryDashboard = () => {
  const [records, setRecords] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [filters, setFilters] = useState({
    project_name: '',
    verdict: '',
    jurisdiction: ''
  });

  const fetchHistory = async () => {
    setLoading(true);
    setError(null);
    try {
      const params = new URLSearchParams();
      if (filters.project_name) params.append('project_name', filters.project_name);
      if (filters.verdict) params.append('verdict', filters.verdict);
      if (filters.jurisdiction) params.append('jurisdiction', filters.jurisdiction);

      const url = `http://localhost:8000/history?${params.toString()}`;
      const res = await fetch(url);
      const data = await res.json();
      
      if (!res.ok || !data.success) {
        const msg = data.error?.message || data.detail || `Error: ${res.status}`;
        throw new Error(msg);
      }

      setRecords(data.data.records);
    } catch (err) {
      setError(err.message === 'Failed to fetch' ? 'Backend API unavailable. Failed to load history.' : err.message);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchHistory();
  }, []);

  const handleFilterChange = (e) => {
    const { name, value } = e.target;
    setFilters(prev => ({ ...prev, [name]: value }));
  };

  const applyFilters = (e) => {
    e.preventDefault();
    fetchHistory();
  };

  const resetFilters = () => {
    setFilters({ project_name: '', verdict: '', jurisdiction: '' });
    // Note: useEffect won't trigger if we just set state, we need to fetch manually or depend on filters
  };

  return (
    <div style={{ marginTop: '30px', padding: '20px', border: '1px solid #ddd', borderRadius: '8px' }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '20px' }}>
        <h2>Validation History</h2>
        <button onClick={fetchHistory} style={{ padding: '8px 16px', cursor: 'pointer' }}>Refresh</button>
      </div>

      <form onSubmit={applyFilters} style={{ marginBottom: '20px', display: 'flex', gap: '10px', flexWrap: 'wrap' }}>
        <input
          type="text"
          name="project_name"
          placeholder="Project Name"
          value={filters.project_name}
          onChange={handleFilterChange}
          style={{ padding: '8px' }}
        />
        <select name="verdict" value={filters.verdict} onChange={handleFilterChange} style={{ padding: '8px' }}>
          <option value="">All Verdicts</option>
          <option value="PASS">PASS</option>
          <option value="FAIL">FAIL</option>
          <option value="INSUFFICIENT_DATA">INSUFFICIENT_DATA</option>
        </select>
        <select name="jurisdiction" value={filters.jurisdiction} onChange={handleFilterChange} style={{ padding: '8px' }}>
          <option value="">All Jurisdictions</option>
          <option value="NBC">NBC</option>
          <option value="UDCPR">UDCPR</option>
          <option value="LOCAL">LOCAL</option>
        </select>
        <button type="submit" style={{ padding: '8px 16px', cursor: 'pointer', backgroundColor: '#007bff', color: 'white', border: 'none', borderRadius: '4px' }}>Filter</button>
        <button type="button" onClick={resetFilters} style={{ padding: '8px 16px', cursor: 'pointer' }}>Reset</button>
      </form>

      {loading && <div>Loading history...</div>}
      {error && <div style={{ color: 'red' }}>Error: {error}</div>}

      {!loading && !error && (
        <div style={{ overflowX: 'auto' }}>
          <table style={{ width: '100%', borderCollapse: 'collapse', marginTop: '10px' }}>
            <thead>
              <tr style={{ backgroundColor: '#f2f2f2', textAlign: 'left' }}>
                <th style={{ padding: '12px', borderBottom: '1px solid #ddd' }}>Project Name</th>
                <th style={{ padding: '12px', borderBottom: '1px solid #ddd' }}>Jurisdiction</th>
                <th style={{ padding: '12px', borderBottom: '1px solid #ddd' }}>Width</th>
                <th style={{ padding: '12px', borderBottom: '1px solid #ddd' }}>Occ.</th>
                <th style={{ padding: '12px', borderBottom: '1px solid #ddd' }}>Verdict</th>
                <th style={{ padding: '12px', borderBottom: '1px solid #ddd' }}>Rules Applied</th>
                <th style={{ padding: '12px', borderBottom: '1px solid #ddd' }}>Timestamp</th>
              </tr>
            </thead>
            <tbody>
              {records.length === 0 ? (
                <tr>
                  <td colSpan="7" style={{ padding: '20px', textAlign: 'center' }}>No history records found.</td>
                </tr>
              ) : (
                records.map((record) => (
                  <tr key={record.id} style={{ borderBottom: '1px solid #eee' }}>
                    <td style={{ padding: '10px' }}>{record.project_name}</td>
                    <td style={{ padding: '10px' }}>{record.jurisdiction}</td>
                    <td style={{ padding: '10px' }}>{record.corridor_width}mm</td>
                    <td style={{ padding: '10px' }}>{record.occupancy}</td>
                    <td style={{ padding: '10px', fontWeight: 'bold', color: record.verdict === 'PASS' ? 'green' : (record.verdict === 'FAIL' ? 'red' : 'orange') }}>
                      {record.verdict}
                    </td>
                    <td style={{ padding: '10px', fontSize: '0.85em' }}>
                      {record.rules_applied && record.rules_applied.length > 0 ? (
                        <div style={{ display: 'flex', flexWrap: 'wrap', gap: '4px' }}>
                          {record.rules_applied.map((rule, idx) => (
                            <span key={idx} style={{ backgroundColor: '#e9ecef', padding: '2px 6px', borderRadius: '4px' }}>{rule}</span>
                          ))}
                        </div>
                      ) : '-'}
                    </td>
                    <td style={{ padding: '10px', fontSize: '0.8em', color: '#666' }}>
                      {new Date(record.timestamp).toLocaleString()}
                    </td>
                  </tr>
                ))
              )}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
};

export default HistoryDashboard;
