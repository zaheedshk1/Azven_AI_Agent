import React from 'react';

const MultiAgentActivityFeed = ({ traces }) => {
  const sortedTraces = [...(traces || [])].reverse();

  return (
    <div className="activity-feed">
      {sortedTraces.map((trace, index) => (
        <div key={trace.id} style={{
          padding: '12px',
          borderLeft: `3px solid ${getTypeColor(trace.type)}`,
          backgroundColor: 'rgba(255,255,255,0.03)',
          marginBottom: '10px',
          borderRadius: '0 4px 4px 0'
        }}>
          <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '5px' }}>
            <span style={{ fontSize: '0.8rem', fontWeight: 'bold', color: getTypeColor(trace.type) }}>
              {trace.type}
            </span>
            <span style={{ fontSize: '0.7rem', color: '#666' }}>
              {new Date(trace.timestamp).toLocaleTimeString()}
            </span>
          </div>
          <div style={{ fontSize: '0.9rem', marginBottom: '8px' }}>{trace.description}</div>
          <div style={{ display: 'flex', flexWrap: 'wrap', gap: '5px' }}>
            {trace.involved_agents.map(agent => (
              <span key={agent} style={{
                fontSize: '0.7rem',
                padding: '2px 6px',
                backgroundColor: '#333',
                borderRadius: '10px',
                color: '#aaa'
              }}>
                {agent}
              </span>
            ))}
          </div>
        </div>
      ))}
      {sortedTraces.length === 0 && <p style={{ color: '#555', fontStyle: 'italic' }}>Waiting for coordination events...</p>}
    </div>
  );
};

const getTypeColor = (type) => {
  switch (type) {
    case 'PROPAGATION': return '#4da6ff';
    case 'SYNCHRONIZATION': return '#ffcc00';
    case 'OPTIMIZATION': return '#4dff4d';
    case 'CONFLICT': return '#ff4d4d';
    case 'INTENT_EVOLUTION': return '#cc33ff';
    default: return '#999';
  }
};

export default MultiAgentActivityFeed;
