import React from 'react';

const ClientRecommendationConsole = ({ bundle }) => {
  const recommendations = bundle?.recommendations || [];
  const conflicts = bundle?.conflicts || [];

  return (
    <div className="recommendation-console" style={{ padding: '15px', background: 'rgba(255,255,255,0.02)', borderLeft: '1px solid #333' }}>
      <h3 style={{ marginBottom: '15px' }}>AI Live Guidance</h3>
      
      {conflicts.length > 0 && (
        <div className="conflicts-section" style={{ marginBottom: '25px' }}>
          <h4 style={{ color: '#ff4d4d', fontSize: '0.9rem', marginBottom: '10px' }}>Conflict Warnings</h4>
          <div style={{ display: 'grid', gap: '10px' }}>
            {conflicts.map((c, i) => (
              <div key={i} style={{ padding: '12px', border: '1px solid #ff4d4d44', background: '#ff4d4d11', borderRadius: '8px', fontSize: '0.85rem' }}>
                <div style={{ fontWeight: 'bold', marginBottom: '5px' }}>{c.description}</div>
                <div style={{ color: '#aaa', fontSize: '0.8rem' }}>Resolution: {c.resolution_strategy}</div>
              </div>
            ))}
          </div>
        </div>
      )}

      <div className="recommendation-feed">
        <h4 style={{ color: '#007bff', fontSize: '0.9rem', marginBottom: '10px' }}>Smart Suggestions</h4>
        {recommendations.length > 0 ? (
          <div style={{ display: 'grid', gap: '12px' }}>
            {recommendations.map(r => (
              <div key={r.id} style={{ padding: '15px', background: '#222', borderRadius: '10px', border: '1px solid #333' }}>
                <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '8px' }}>
                  <span style={{ fontWeight: 'bold' }}>{r.title}</span>
                  <span style={{ 
                    fontSize: '0.7rem', 
                    padding: '2px 6px', 
                    borderRadius: '4px', 
                    background: r.priority === 'HIGH' ? '#ff4d4d' : '#444' 
                  }}>
                    {r.priority}
                  </span>
                </div>
                <div style={{ fontSize: '0.85rem', color: '#ccc', marginBottom: '10px' }}>{r.description}</div>
                <div style={{ fontSize: '0.75rem', color: '#666', borderTop: '1px solid #333', paddingTop: '8px' }}>
                  <strong>AI Logic:</strong> {r.reasoning}
                </div>
                <div style={{ marginTop: '8px', display: 'flex', gap: '10px' }}>
                   <div style={{ fontSize: '0.7rem' }}>Impact: <span style={{ color: '#007bff' }}>{(r.impact_score * 100).toFixed(0)}%</span></div>
                   <div style={{ fontSize: '0.7rem' }}>Feasibility: <span style={{ color: '#4dff4d' }}>{(r.feasibility_score * 100).toFixed(0)}%</span></div>
                </div>
              </div>
            ))}
          </div>
        ) : (
          <p style={{ fontStyle: 'italic', color: '#555', textAlign: 'center', marginTop: '40px' }}>
            Continue onboarding to receive live AI guidance.
          </p>
        )}
      </div>
    </div>
  );
};

export default ClientRecommendationConsole;
