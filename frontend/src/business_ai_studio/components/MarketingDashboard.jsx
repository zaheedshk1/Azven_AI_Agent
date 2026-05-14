import React from 'react';

const MarketingDashboard = ({ marketing }) => {
  const { analytics, campaigns } = marketing;

  return (
    <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '20px' }}>
      {/* Campaign List */}
      <div className="card" style={cardStyle}>
        <h3 style={cardTitleStyle}>Active AI Campaigns</h3>
        <div style={{ padding: '15px' }}>
          {campaigns.length > 0 ? (
            campaigns.map((camp, idx) => (
              <div key={idx} style={campaignItemStyle}>
                <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
                  <span style={{ fontWeight: 'bold' }}>{camp.name || 'Untitled Campaign'}</span>
                  <span style={{ 
                    fontSize: '10px', 
                    padding: '2px 6px', 
                    backgroundColor: camp.status === 'ACTIVE' ? 'rgba(74, 222, 128, 0.2)' : 'rgba(148, 163, 184, 0.2)',
                    color: camp.status === 'ACTIVE' ? '#4ade80' : '#94a3b8',
                    borderRadius: '10px'
                  }}>{camp.status || 'PENDING'}</span>
                </div>
                <div style={{ fontSize: '11px', color: '#94a3b8', marginTop: '5px' }}>
                  Platform: {camp.platform} | Reach: {camp.reach?.toLocaleString()}
                </div>
                <div style={{ marginTop: '8px', display: 'flex', gap: '10px' }}>
                  <div style={{ flex: 1 }}>
                    <div style={{ fontSize: '9px', color: '#64748b' }}>ROI</div>
                    <div style={{ fontSize: '12px', color: '#38bdf8' }}>{camp.roi || '4.2x'}</div>
                  </div>
                  <div style={{ flex: 1 }}>
                    <div style={{ fontSize: '9px', color: '#64748b' }}>Engagement</div>
                    <div style={{ fontSize: '12px', color: '#4ade80' }}>{camp.engagement || '8.5%'}</div>
                  </div>
                </div>
              </div>
            ))
          ) : (
            <p style={{ color: '#64748b', textAlign: 'center' }}>No active campaigns.</p>
          )}
          <button style={actionBtnStyle}>+ Create New Campaign</button>
        </div>
      </div>

      {/* Analytics Overview */}
      <div className="card" style={cardStyle}>
        <h3 style={cardTitleStyle}>Marketing Intelligence</h3>
        <div style={{ padding: '20px' }}>
          <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '15px', marginBottom: '20px' }}>
            <div style={statBoxStyle}>
              <div style={{ fontSize: '10px', color: '#94a3b8' }}>Total Impressions</div>
              <div style={{ fontSize: '20px', fontWeight: 'bold' }}>{analytics.total_impressions?.toLocaleString() || '1.2M'}</div>
            </div>
            <div style={statBoxStyle}>
              <div style={{ fontSize: '10px', color: '#94a3b8' }}>Avg. CPC</div>
              <div style={{ fontSize: '20px', fontWeight: 'bold' }}>₹{analytics.avg_cpc || '12.4'}</div>
            </div>
          </div>

          <h4 style={{ fontSize: '12px', color: '#cbd5e1', marginBottom: '10px' }}>Audience Insights</h4>
          <div style={{ space: '10px' }}>
            <AudienceRow label="Architects" val="35%" />
            <AudienceRow label="Luxury Homeowners" val="42%" />
            <AudienceRow label="Commercial Developers" val="18%" />
            <AudienceRow label="Interior Designers" val="5%" />
          </div>
        </div>
      </div>

      {/* Platform Performance Detail */}
      <div className="card" style={{ ...cardStyle, gridColumn: 'span 2' }}>
        <h3 style={cardTitleStyle}>Platform ROAS Tracking</h3>
        <div style={{ padding: '15px', display: 'flex', justifyContent: 'space-around' }}>
          <PlatformMetric label="Instagram" roas="5.2" cost="₹45k" revenue="₹2.3L" />
          <PlatformMetric label="LinkedIn" roas="3.8" cost="₹80k" revenue="₹3.0L" />
          <PlatformMetric label="Google Ads" roas="4.5" cost="₹30k" revenue="₹1.35L" />
          <PlatformMetric label="Direct/Email" roas="12.0" cost="₹5k" revenue="₹60k" />
        </div>
      </div>
    </div>
  );
};

const AudienceRow = ({ label, val }) => (
  <div style={{ display: 'flex', alignItems: 'center', gap: '10px', marginBottom: '8px' }}>
    <div style={{ flex: 1, fontSize: '11px' }}>{label}</div>
    <div style={{ flex: 2, height: '6px', backgroundColor: 'rgba(255,255,255,0.05)', borderRadius: '3px' }}>
      <div style={{ width: val, height: '100%', backgroundColor: '#38bdf8', borderRadius: '3px' }}></div>
    </div>
    <div style={{ flex: 0.5, fontSize: '10px', textAlign: 'right', color: '#94a3b8' }}>{val}</div>
  </div>
);

const PlatformMetric = ({ label, roas, cost, revenue }) => (
  <div style={{ textAlign: 'center', padding: '10px', borderRight: '1px solid rgba(255,255,255,0.05)', flex: 1 }}>
    <div style={{ fontSize: '12px', fontWeight: 'bold', marginBottom: '10px' }}>{label}</div>
    <div style={{ fontSize: '18px', color: '#4ade80' }}>{roas}x</div>
    <div style={{ fontSize: '10px', color: '#64748b' }}>ROAS</div>
    <div style={{ marginTop: '10px', fontSize: '11px' }}>
      <span style={{ color: '#94a3b8' }}>Cost: </span>{cost}
    </div>
    <div style={{ fontSize: '11px' }}>
      <span style={{ color: '#94a3b8' }}>Rev: </span>{revenue}
    </div>
  </div>
);

const campaignItemStyle = {
  padding: '12px',
  backgroundColor: 'rgba(255,255,255,0.03)',
  borderRadius: '8px',
  marginBottom: '10px',
  border: '1px solid rgba(255,255,255,0.05)'
};

const actionBtnStyle = {
  width: '100%',
  padding: '10px',
  backgroundColor: 'rgba(56, 189, 248, 0.1)',
  border: '1px dashed #38bdf8',
  color: '#38bdf8',
  borderRadius: '8px',
  cursor: 'pointer',
  marginTop: '10px',
  fontSize: '12px'
};

const statBoxStyle = {
  padding: '12px',
  backgroundColor: 'rgba(255,255,255,0.03)',
  borderRadius: '8px',
  border: '1px solid rgba(255,255,255,0.05)'
};

const cardStyle = {
  backgroundColor: 'rgba(30, 41, 59, 0.5)',
  backdropFilter: 'blur(10px)',
  border: '1px solid rgba(255, 255, 255, 0.1)',
  borderRadius: '12px',
  overflow: 'hidden'
};

const cardTitleStyle = {
  fontSize: '14px',
  fontWeight: '600',
  padding: '15px',
  borderBottom: '1px solid rgba(255, 255, 255, 0.05)',
  margin: 0,
  color: '#cbd5e1'
};

export default MarketingDashboard;
