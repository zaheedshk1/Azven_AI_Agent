import React from 'react';

const IntentPropagationTimeline = ({ intent }) => {
  if (!intent || !intent.intents) {
    return <p style={{ color: '#555', fontStyle: 'italic' }}>No design intent mapped yet.</p>;
  }

  return (
    <div className="intent-timeline">
      <div style={{ marginBottom: '15px', padding: '10px', backgroundColor: 'rgba(77, 255, 77, 0.1)', borderRadius: '6px' }}>
        <div style={{ fontSize: '0.8rem', color: '#4dff4d' }}>Global Intent Alignment</div>
        <div style={{ fontSize: '1.5rem', fontWeight: 'bold' }}>{(intent.global_score * 100).toFixed(0)}%</div>
      </div>

      {Object.entries(intent.intents).map(([type, model]) => (
        <div key={type} style={{ marginBottom: '20px', padding: '10px', border: '1px solid #333', borderRadius: '8px' }}>
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '10px' }}>
            <span style={{ fontWeight: 'bold', textTransform: 'uppercase', color: '#4da6ff' }}>{type} INTENT</span>
            <span style={{ fontSize: '0.8rem', color: '#999' }}>Confidence: {(model.confidence * 100).toFixed(0)}%</span>
          </div>
          
          <div style={{ fontSize: '0.85rem', marginBottom: '8px' }}>
            <div style={{ color: '#666', marginBottom: '4px' }}>Goals:</div>
            <ul style={{ margin: 0, paddingLeft: '20px' }}>
              {model.goals.map((g, i) => <li key={i}>{g}</li>)}
            </ul>
          </div>

          <div style={{ fontSize: '0.85rem' }}>
            <div style={{ color: '#666', marginBottom: '4px' }}>Inferred Reasoning:</div>
            <p style={{ margin: 0, color: '#aaa', fontStyle: 'italic' }}>{model.reasoning[0]}</p>
          </div>
        </div>
      ))}
    </div>
  );
};

export default IntentPropagationTimeline;
