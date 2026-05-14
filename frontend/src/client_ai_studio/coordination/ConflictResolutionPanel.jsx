import React from 'react';

const ConflictResolutionPanel = ({ conflicts }) => {
  return (
    <div className="conflict-panel">
      {conflicts && conflicts.length > 0 ? (
        conflicts.map(conflict => (
          <div key={conflict.id} style={{
            padding: '15px',
            border: '1px solid #ff4d4d',
            borderRadius: '8px',
            backgroundColor: 'rgba(255, 77, 77, 0.05)',
            marginBottom: '15px'
          }}>
            <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '10px' }}>
              <span style={{ fontWeight: 'bold', color: '#ff4d4d' }}>{conflict.conflict_type}</span>
              <span style={{
                fontSize: '0.7rem',
                padding: '2px 8px',
                backgroundColor: '#ff4d4d',
                borderRadius: '4px',
                color: 'white'
              }}>{conflict.severity}</span>
            </div>
            
            <p style={{ fontSize: '0.9rem', margin: '0 0 10px 0' }}>{conflict.description}</p>
            
            <div style={{
              padding: '10px',
              backgroundColor: 'rgba(255, 255, 255, 0.05)',
              borderRadius: '6px',
              fontSize: '0.85rem'
            }}>
              <div style={{ color: '#4dff4d', marginBottom: '5px', fontWeight: 'bold' }}>Resolution Strategy:</div>
              <div style={{ color: '#aaa' }}>{conflict.resolution_strategy}</div>
            </div>

            <div style={{ marginTop: '10px', display: 'flex', gap: '5px' }}>
              {conflict.agents.map(agent => (
                <span key={agent} style={{ fontSize: '0.7rem', color: '#666' }}>@{agent}</span>
              ))}
            </div>
          </div>
        ))
      ) : (
        <div style={{ textAlign: 'center', padding: '40px 20px', color: '#555' }}>
          <div style={{ fontSize: '2rem', marginBottom: '10px' }}>✅</div>
          <p>All agent intents are currently synchronized. No conflicts detected.</p>
        </div>
      )}
    </div>
  );
};

export default ConflictResolutionPanel;
