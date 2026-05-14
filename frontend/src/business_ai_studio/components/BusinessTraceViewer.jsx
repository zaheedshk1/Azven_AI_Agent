import React from 'react';

const BusinessTraceViewer = () => {
  const traces = [
    { id: 'T1', type: 'LEAD_SCORING', details: 'Lead "Rajesh K." scored 92% based on luxury preference and immediate budget availability.', time: '10:00 AM' },
    { id: 'T2', type: 'CAMPAIGN_OPTIMIZATION', details: 'Campaign "Instagram_Luxury" budget increased by 20% due to high conversion signals in Hyderabad region.', time: '10:15 AM' },
    { id: 'T3', type: 'PROPOSAL_ADAPTATION', details: 'Proposal for "Sky Villa" adapted with "Phased Payment" logic to match client financial profile.', time: '10:45 AM' },
    { id: 'T4', type: 'ANOMALY_RESOLUTION', details: 'Conversion drop anomaly resolved by re-targeting warm leads with automated WhatsApp follow-ups.', time: '11:00 AM' }
  ];

  return (
    <div className="card" style={cardStyle}>
      <h3 style={cardTitleStyle}>Explainable Business Reasoning (Trace Log)</h3>
      <div style={{ padding: '20px' }}>
        <div style={{ display: 'flex', flexDirection: 'column', gap: '0' }}>
          {traces.map((trace, idx) => (
            <div key={trace.id} style={{
              display: 'flex',
              gap: '20px',
              padding: '15px 0',
              borderBottom: idx === traces.length - 1 ? 'none' : '1px solid rgba(255,255,255,0.05)'
            }}>
              <div style={{ width: '80px', fontSize: '10px', color: '#64748b', pt: '4px' }}>{trace.time}</div>
              <div style={{ flex: 0.2 }}>
                <span style={{ 
                  fontSize: '9px', 
                  fontWeight: 'bold', 
                  color: '#38bdf8', 
                  backgroundColor: 'rgba(56, 189, 248, 0.1)', 
                  padding: '2px 6px', 
                  borderRadius: '4px' 
                }}>{trace.type}</span>
              </div>
              <div style={{ flex: 1, fontSize: '12px', color: '#cbd5e1', lineHeight: '1.5' }}>
                {trace.details}
                <div style={{ marginTop: '8px' }}>
                   <button style={traceBtnStyle}>View Symbolic Reasoning</button>
                   <button style={traceBtnStyle}>Download Trace PDF</button>
                </div>
              </div>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
};

const traceBtnStyle = {
  fontSize: '10px',
  backgroundColor: 'rgba(255,255,255,0.05)',
  border: '1px solid rgba(255,255,255,0.1)',
  color: '#94a3b8',
  padding: '4px 8px',
  borderRadius: '4px',
  marginRight: '10px',
  cursor: 'pointer'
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

export default BusinessTraceViewer;
