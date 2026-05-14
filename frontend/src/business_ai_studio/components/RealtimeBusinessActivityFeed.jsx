import React from 'react';

const RealtimeBusinessActivityFeed = ({ events }) => {
  return (
    <div style={{
      width: '300px',
      backgroundColor: 'rgba(2, 6, 23, 0.9)',
      backdropFilter: 'blur(15px)',
      borderLeft: '1px solid rgba(255, 255, 255, 0.1)',
      display: 'flex',
      flexDirection: 'column',
      height: '100vh',
      zIndex: 100
    }}>
      <div style={{ padding: '20px', borderBottom: '1px solid rgba(255, 255, 255, 0.1)' }}>
        <h3 style={{ fontSize: '14px', fontWeight: 'bold', color: '#38bdf8' }}>Real-time Intelligence</h3>
      </div>
      
      <div style={{ flex: 1, overflowY: 'auto', padding: '10px' }}>
        {events.length > 0 ? (
          events.map((event, idx) => (
            <div key={idx} style={{
              padding: '12px',
              backgroundColor: 'rgba(255,255,255,0.03)',
              borderRadius: '6px',
              marginBottom: '10px',
              border: '1px solid rgba(255,255,255,0.05)',
              fontSize: '11px'
            }}>
              <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '5px' }}>
                <span style={{ color: '#94a3b8', fontWeight: 'bold' }}>{event.type}</span>
                <span style={{ color: '#64748b' }}>{new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit', second: '2-digit' })}</span>
              </div>
              <div style={{ color: '#cbd5e1' }}>
                {event.type === 'KPI_UPDATE' ? 'Business KPIs refreshed.' : 
                 event.type === 'EXECUTIVE_ALERT' ? event.payload.message : 
                 JSON.stringify(event.payload).substring(0, 100)}
              </div>
            </div>
          ))
        ) : (
          <div style={{ textAlign: 'center', color: '#64748b', padding: '40px' }}>
            Awaiting business signals...
          </div>
        )}
      </div>

      <div style={{ padding: '15px', backgroundColor: 'rgba(0,0,0,0.2)', fontSize: '10px', color: '#4ade80' }}>
        ● STREAMING CONNECTED
      </div>
    </div>
  );
};

export default RealtimeBusinessActivityFeed;
