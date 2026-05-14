import React from 'react';

const RiskScoreWidget = ({ riskData, loading }) => {
  const score = riskData?.overall_score || 0;
  const breakdown = riskData?.breakdown || {};

  const getScoreColor = (s) => {
    if (s >= 80) return '#28a745';
    if (s >= 50) return '#ffc107';
    return '#dc3545';
  };

  return (
    <div style={{
      backgroundColor: '#fff',
      padding: '16px',
      borderRadius: '8px',
      boxShadow: '0 2px 8px rgba(0,0,0,0.1)',
      marginBottom: '16px',
      border: '1px solid #eee'
    }}>
      <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', marginBottom: '16px' }}>
        <h4 style={{ margin: 0, fontSize: '14px', color: '#495057' }}>Project Health Score</h4>
        <div style={{
          fontSize: '20px',
          fontWeight: 'bold',
          color: getScoreColor(score)
        }}>
          {loading ? '--' : score}%
        </div>
      </div>

      <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '12px' }}>
        {Object.entries(breakdown).map(([key, val]) => (
          <div key={key}>
            <div style={{ fontSize: '10px', color: '#6c757d', textTransform: 'uppercase', marginBottom: '4px' }}>
              {key.replace('_', ' ')}
            </div>
            <div style={{ height: '4px', backgroundColor: '#e9ecef', borderRadius: '2px', overflow: 'hidden' }}>
              <div style={{ 
                height: '100%', 
                width: `${val}%`, 
                backgroundColor: getScoreColor(val) 
              }} />
            </div>
            <div style={{ fontSize: '11px', color: '#495057', marginTop: '2px', textAlign: 'right' }}>
              {val}%
            </div>
          </div>
        ))}
      </div>
    </div>
  );
};

export default RiskScoreWidget;
