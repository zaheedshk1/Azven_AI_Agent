import React from 'react';

const RequirementEvolutionTimeline = ({ events }) => {
  return (
    <div className="evolution-timeline" style={{ padding: '15px', background: 'rgba(255,255,255,0.03)', borderRadius: '12px', marginTop: '30px' }}>
      <h3 style={{ borderBottom: '1px solid #333', paddingBottom: '10px', marginBottom: '15px' }}>Requirement Evolution</h3>
      
      <div style={{ display: 'grid', gap: '15px', position: 'relative' }}>
        <div style={{ position: 'absolute', left: '7px', top: '5px', bottom: '5px', width: '2px', background: '#333' }}></div>
        
        {events && events.length > 0 ? events.map((event, i) => (
          <div key={i} style={{ paddingLeft: '25px', position: 'relative' }}>
            <div style={{ position: 'absolute', left: '0', top: '5px', width: '15px', height: '15px', borderRadius: '50%', background: '#007bff', border: '3px solid #111' }}></div>
            <div style={{ fontSize: '0.8rem', color: '#888' }}>{new Date(event.timestamp).toLocaleTimeString()}</div>
            <div style={{ fontWeight: 'bold', margin: '3px 0' }}>{event.title}</div>
            <div style={{ fontSize: '0.85rem', color: '#ccc' }}>{event.description}</div>
          </div>
        )) : (
          <p style={{ fontStyle: 'italic', color: '#555', paddingLeft: '25px' }}>Requirement changes will appear here as you progress.</p>
        )}
      </div>
    </div>
  );
};

export default RequirementEvolutionTimeline;
