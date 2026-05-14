import React from 'react';

const OptimizationScoringPanel = ({ intent }) => {
  if (!intent || !intent.intents) {
    return <p style={{ color: '#555', fontStyle: 'italic' }}>No optimization metrics available.</p>;
  }

  // Derived dimensions from intent models
  const dimensions = [
    { label: 'Spatial Efficiency', score: intent.intents.SPATIAL?.confidence || 0.5 },
    { label: 'Financial Realism', score: intent.intents.FINANCIAL?.confidence || 0.5 },
    { label: 'Emotional Resonance', score: intent.intents.EMOTIONAL?.confidence || 0.5 },
    { label: 'Wellness Focus', score: intent.intents.WELLNESS?.confidence || 0.5 },
    { label: 'Family Suitability', score: 0.85 }, // Mock for now
    { label: 'Privacy Control', score: intent.intents.SPATIAL?.priority || 0.5 }
  ];

  return (
    <div className="optimization-panel">
      <div style={{ marginBottom: '20px' }}>
        <h4 style={{ margin: '0 0 10px 0', fontSize: '0.9rem', color: '#666' }}>Design Optimization Metrics</h4>
        {dimensions.map(dim => (
          <div key={dim.label} style={{ marginBottom: '15px' }}>
            <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: '0.85rem', marginBottom: '5px' }}>
              <span>{dim.label}</span>
              <span style={{ color: getScoreColor(dim.score) }}>{(dim.score * 100).toFixed(0)}%</span>
            </div>
            <div style={{ width: '100%', height: '6px', backgroundColor: '#333', borderRadius: '3px' }}>
              <div style={{
                width: `${dim.score * 100}%`,
                height: '100%',
                backgroundColor: getScoreColor(dim.score),
                borderRadius: '3px',
                transition: 'width 0.5s ease-in-out'
              }} />
            </div>
          </div>
        ))}
      </div>

      <div style={{
        padding: '15px',
        backgroundColor: 'rgba(77, 255, 77, 0.05)',
        border: '1px solid rgba(77, 255, 77, 0.2)',
        borderRadius: '8px'
      }}>
        <div style={{ fontSize: '0.85rem', color: '#4dff4d', fontWeight: 'bold', marginBottom: '8px' }}>Optimization Strategy</div>
        <p style={{ fontSize: '0.8rem', margin: 0, color: '#aaa', lineHeight: '1.4' }}>
          The system is currently prioritizing <strong>{dimensions.sort((a,b) => b.score - a.score)[0].label}</strong> based on detected client intent. 
          Agents have been instructed to optimize room proportions and material selections to maintain this design focus.
        </p>
      </div>
    </div>
  );
};

const getScoreColor = (score) => {
  if (score > 0.8) return '#4dff4d';
  if (score > 0.6) return '#4da6ff';
  if (score > 0.4) return '#ffcc00';
  return '#ff4d4d';
};

export default OptimizationScoringPanel;
