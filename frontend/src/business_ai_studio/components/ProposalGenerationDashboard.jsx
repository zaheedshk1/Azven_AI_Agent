import React from 'react';

const ProposalGenerationDashboard = ({ proposals }) => {
  return (
    <div style={{ display: 'grid', gridTemplateColumns: '1fr 300px', gap: '20px' }}>
      {/* Proposal List */}
      <div className="card" style={cardStyle}>
        <h3 style={cardTitleStyle}>Active Proposals</h3>
        <div style={{ padding: '0 15px' }}>
          <table style={{ width: '100%', borderCollapse: 'collapse' }}>
            <thead>
              <tr style={{ borderBottom: '1px solid rgba(255,255,255,0.05)', fontSize: '11px', color: '#64748b' }}>
                <th style={thStyle}>CLIENT</th>
                <th style={thStyle}>PROJECT</th>
                <th style={thStyle}>VALUE</th>
                <th style={thStyle}>STATUS</th>
                <th style={thStyle}>LAST UPDATED</th>
                <th style={thStyle}>ACTION</th>
              </tr>
            </thead>
            <tbody>
              {proposals.map((prop, idx) => (
                <tr key={idx} style={{ borderBottom: '1px solid rgba(255,255,255,0.02)', fontSize: '12px' }}>
                  <td style={tdStyle}>{prop.client_name}</td>
                  <td style={tdStyle}>{prop.project_type}</td>
                  <td style={tdStyle}>₹{prop.value?.toLocaleString()}</td>
                  <td style={tdStyle}>
                    <span style={{ 
                      fontSize: '10px', 
                      padding: '2px 6px', 
                      backgroundColor: prop.status === 'APPROVED' ? 'rgba(74, 222, 128, 0.1)' : 'rgba(251, 191, 36, 0.1)',
                      color: prop.status === 'APPROVED' ? '#4ade80' : '#fbbf24',
                      borderRadius: '4px'
                    }}>{prop.status}</span>
                  </td>
                  <td style={tdStyle}>{prop.updated_at || '2 hours ago'}</td>
                  <td style={tdStyle}>
                    <button style={tinyBtnStyle}>View</button>
                    <button style={tinyBtnStyle}>Edit</button>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
          {proposals.length === 0 && (
            <p style={{ textAlign: 'center', color: '#64748b', padding: '40px' }}>No active proposals found.</p>
          )}
        </div>
      </div>

      {/* Generation Panel */}
      <div style={{ display: 'flex', flexDirection: 'column', gap: '20px' }}>
        <div className="card" style={cardStyle}>
          <h3 style={cardTitleStyle}>AI Proposal Generator</h3>
          <div style={{ padding: '15px' }}>
            <div style={inputGroupStyle}>
              <label style={labelStyle}>Select Lead</label>
              <select style={inputStyle}>
                <option>Emerald Heights (Rajesh K.)</option>
                <option>Sky Villa (Anita S.)</option>
              </select>
            </div>
            <div style={inputGroupStyle}>
              <label style={labelStyle}>Proposal Type</label>
              <select style={inputStyle}>
                <option>Full Architectural Service</option>
                <option>Interior Design Only</option>
                <option>Project Management</option>
              </select>
            </div>
            <div style={inputGroupStyle}>
              <label style={labelStyle}>Price Strategy</label>
              <select style={inputStyle}>
                <option>Premium (Value-based)</option>
                <option>Competitive</option>
                <option>Fixed Fee</option>
              </select>
            </div>
            <button style={genBtnStyle}>Generate Proposal</button>
          </div>
        </div>

        <div className="card" style={cardStyle}>
          <h3 style={cardTitleStyle}>Proposal Health</h3>
          <div style={{ padding: '15px' }}>
            <MetricItem label="Avg. Acceptance" val="78%" />
            <MetricItem label="Turnaround Time" val="4.2h" />
            <MetricItem label="Revision Rate" val="12%" />
          </div>
        </div>
      </div>
    </div>
  );
};

const MetricItem = ({ label, val }) => (
  <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '10px', fontSize: '12px' }}>
    <span style={{ color: '#94a3b8' }}>{label}</span>
    <span style={{ fontWeight: 'bold' }}>{val}</span>
  </div>
);

const thStyle = { textAlign: 'left', padding: '12px 10px', fontWeight: '500' };
const tdStyle = { padding: '15px 10px' };
const tinyBtnStyle = { 
  backgroundColor: 'rgba(255,255,255,0.05)', 
  border: '1px solid rgba(255,255,255,0.1)', 
  color: '#cbd5e1', 
  padding: '3px 8px', 
  fontSize: '10px', 
  borderRadius: '3px', 
  marginRight: '5px',
  cursor: 'pointer'
};

const inputGroupStyle = { marginBottom: '15px' };
const labelStyle = { display: 'block', fontSize: '11px', color: '#94a3b8', marginBottom: '5px' };
const inputStyle = { 
  width: '100%', 
  padding: '8px', 
  backgroundColor: 'rgba(15, 23, 42, 0.5)', 
  border: '1px solid rgba(255,255,255,0.1)', 
  borderRadius: '4px', 
  color: '#fff', 
  fontSize: '12px' 
};
const genBtnStyle = { 
  width: '100%', 
  padding: '12px', 
  backgroundColor: '#38bdf8', 
  border: 'none', 
  color: '#0f172a', 
  borderRadius: '6px', 
  fontWeight: 'bold', 
  cursor: 'pointer',
  marginTop: '10px'
};

const cardStyle = {
  backgroundColor: 'rgba(30, 41, 59, 0.5)',
  backdropFilter: 'blur(10px)',
  border: '1px solid rgba(255, 255, 255, 0.1)',
  borderRadius: '12px',
  overflow: 'hidden'
};

const cardTitleStyle = {
  fontSize: '14px',
  fontWeight: '600',
  padding: '15px',
  borderBottom: '1px solid rgba(255, 255, 255, 0.05)',
  margin: 0,
  color: '#cbd5e1'
};

export default ProposalGenerationDashboard;
