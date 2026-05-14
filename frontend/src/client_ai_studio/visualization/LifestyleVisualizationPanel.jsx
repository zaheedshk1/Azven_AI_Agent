import React from 'react';

const LifestyleVisualizationPanel = ({ profile }) => {
  const lifestyle = profile?.lifestyle || [];
  const activities = profile?.activities || [];

  return (
    <div className="lifestyle-viz" style={{ padding: '15px', background: 'rgba(255,255,255,0.03)', borderRadius: '12px' }}>
      <h3 style={{ borderBottom: '1px solid #333', paddingBottom: '10px', marginBottom: '15px' }}>Lifestyle Intelligence</h3>
      
      <div className="lifestyle-tags" style={{ display: 'flex', flexWrap: 'wrap', gap: '8px', marginBottom: '20px' }}>
        {lifestyle.map(tag => (
          <span key={tag} style={{ padding: '6px 12px', background: '#007bff22', border: '1px solid #007bff55', borderRadius: '20px', fontSize: '0.8rem' }}>
            {tag}
          </span>
        ))}
      </div>

      <div className="activity-map">
        <h4 style={{ fontSize: '0.9rem', color: '#888', marginBottom: '10px' }}>Activity Mapping</h4>
        {activities.length > 0 ? (
          <div style={{ display: 'grid', gap: '8px' }}>
            {activities.map(act => (
              <div key={act.id} style={{ display: 'flex', justifyContent: 'space-between', padding: '10px', background: '#222', borderRadius: '6px' }}>
                <span>{act.name}</span>
                <span style={{ color: '#007bff' }}>{act.frequency}</span>
              </div>
            ))}
          </div>
        ) : (
          <p style={{ fontStyle: 'italic', color: '#555' }}>No activities detected yet.</p>
        )}
      </div>

      <div className="usage-prediction" style={{ marginTop: '20px' }}>
        <h4 style={{ fontSize: '0.9rem', color: '#888', marginBottom: '10px' }}>Room Usage Prediction</h4>
        <div style={{ height: '10px', width: '100%', background: '#333', borderRadius: '5px', display: 'flex', overflow: 'hidden' }}>
          <div style={{ width: '40%', height: '100%', background: '#ff4d4d' }} title="Social"></div>
          <div style={{ width: '30%', height: '100%', background: '#4dff4d' }} title="Private"></div>
          <div style={{ width: '20%', height: '100%', background: '#4d4dff' }} title="Work"></div>
          <div style={{ width: '10%', height: '100%', background: '#ffff4d' }} title="Utility"></div>
        </div>
        <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: '0.7rem', marginTop: '5px', color: '#666' }}>
          <span>Social</span>
          <span>Private</span>
          <span>Work</span>
          <span>Utility</span>
        </div>
      </div>
    </div>
  );
};

export default LifestyleVisualizationPanel;
