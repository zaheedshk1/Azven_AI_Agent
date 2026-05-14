import React from 'react';

const BudgetVisualizationPanel = ({ financialData }) => {
  const tier = financialData?.profile?.tier || 'MID_RANGE';
  const realism = financialData?.expectations?.realism_score || 0;
  const budget = financialData?.expectations?.client_budget || 0;

  const getTierColor = (t) => {
    const colors = {
      'ECONOMY': '#4dff4d',
      'MID_RANGE': '#4d4dff',
      'PREMIUM': '#ff4dff',
      'LUXURY': '#ff9933',
      'ULTRA_LUXURY': '#ffd700'
    };
    return colors[t] || '#fff';
  };

  return (
    <div className="budget-viz" style={{ padding: '15px', background: 'rgba(255,255,255,0.03)', borderRadius: '12px' }}>
      <h3 style={{ borderBottom: '1px solid #333', paddingBottom: '10px', marginBottom: '15px' }}>Financial Intelligence</h3>
      
      <div style={{ textAlign: 'center', marginBottom: '20px' }}>
        <div style={{ fontSize: '0.8rem', color: '#888' }}>Detected Tier</div>
        <div style={{ fontSize: '1.5rem', fontWeight: 'bold', color: getTierColor(tier) }}>{tier}</div>
      </div>

      <div className="realism-meter" style={{ marginBottom: '20px' }}>
        <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: '0.8rem', marginBottom: '5px' }}>
          <span>Expectation Realism</span>
          <span>{Math.round(realism * 100)}%</span>
        </div>
        <div style={{ height: '8px', width: '100%', background: '#333', borderRadius: '4px', overflow: 'hidden' }}>
          <div style={{ width: `${realism * 100}%`, height: '100%', background: realism > 0.7 ? '#4dff4d' : realism > 0.4 ? '#ffff4d' : '#ff4d4d' }}></div>
        </div>
      </div>

      <div className="phasing-plan">
        <h4 style={{ fontSize: '0.9rem', color: '#888', marginBottom: '10px' }}>Execution Phasing</h4>
        {financialData?.phasing?.phases ? (
          <div style={{ display: 'grid', gap: '8px' }}>
            {financialData.phasing.phases.map(p => (
              <div key={p.phase_number} style={{ padding: '10px', background: '#222', borderRadius: '6px', fontSize: '0.85rem' }}>
                <div style={{ display: 'flex', justifyContent: 'space-between' }}>
                  <span style={{ fontWeight: 'bold' }}>Phase {p.phase_number}: {p.title}</span>
                  <span style={{ color: p.priority === 'CRITICAL' ? '#ff4d4d' : '#888' }}>{p.priority}</span>
                </div>
                <div style={{ fontSize: '0.75rem', color: '#666', marginTop: '3px' }}>{p.description}</div>
              </div>
            ))}
          </div>
        ) : (
          <p style={{ fontStyle: 'italic', color: '#555' }}>Complete onboarding for phasing plan.</p>
        )}
      </div>

      <div className="roi-insights" style={{ marginTop: '20px' }}>
        <h4 style={{ fontSize: '0.9rem', color: '#888', marginBottom: '10px' }}>High ROI Investments</h4>
        <div style={{ display: 'flex', gap: '5px', overflowX: 'auto' }}>
          {financialData?.roi_analysis?.map((roi, i) => (
            <div key={i} style={{ minWidth: '120px', padding: '10px', background: '#007bff11', border: '1px solid #007bff33', borderRadius: '6px', fontSize: '0.75rem' }}>
              <div style={{ fontWeight: 'bold' }}>{roi.item_name}</div>
              <div style={{ color: '#007bff' }}>Score: {roi.score}</div>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
};

export default BudgetVisualizationPanel;
