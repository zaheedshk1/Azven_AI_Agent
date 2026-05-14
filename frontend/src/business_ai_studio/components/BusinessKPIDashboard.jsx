import React from 'react';

const BusinessKPIDashboard = ({ kpis, executive }) => {
  return (
    <div style={{ display: 'grid', gridTemplateColumns: 'repeat(4, 1fr)', gap: '20px' }}>
      <KPICard label="Monthly Revenue" val={`₹${kpis.revenue?.toLocaleString() || '1.2Cr'}`} trend="+12%" color="#38bdf8" />
      <KPICard label="CAC" val={`₹${kpis.cac || '2,400'}`} trend="-5%" color="#f472b6" />
      <KPICard label="LTV" val={`₹${kpis.ltv || '15L'}`} trend="+8%" color="#4ade80" />
      <KPICard label="Sales Velocity" val={`${kpis.sales_velocity || '14'} days`} trend="-2 days" color="#fbbf24" />

      {/* Chart Placeholders */}
      <div className="card" style={{ ...cardStyle, gridColumn: 'span 2' }}>
        <h3 style={cardTitleStyle}>Lead Source Attribution</h3>
        <div style={{ padding: '20px', height: '250px', display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
          <div style={{ textAlign: 'center', color: '#64748b' }}>
             [ Interactive Attribution Sunburst Chart ]
          </div>
        </div>
      </div>

      <div className="card" style={{ ...cardStyle, gridColumn: 'span 2' }}>
        <h3 style={cardTitleStyle}>Revenue by Project Type</h3>
        <div style={{ padding: '20px', height: '250px', display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
          <div style={{ textAlign: 'center', color: '#64748b' }}>
             [ Interactive Revenue Breakdown Bar Chart ]
          </div>
        </div>
      </div>

      <div className="card" style={{ ...cardStyle, gridColumn: 'span 4' }}>
        <h3 style={cardTitleStyle}>Sales Efficiency Trends</h3>
        <div style={{ padding: '20px', height: '300px', display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
          <div style={{ textAlign: 'center', color: '#64748b' }}>
             [ Real-time Multi-line Efficiency Trend Graph ]
          </div>
        </div>
      </div>
    </div>
  );
};

const KPICard = ({ label, val, trend, color }) => (
  <div className="card" style={cardStyle}>
    <div style={{ padding: '15px' }}>
      <div style={{ fontSize: '11px', color: '#94a3b8', marginBottom: '8px' }}>{label}</div>
      <div style={{ fontSize: '24px', fontWeight: 'bold', color }}>{val}</div>
      <div style={{ fontSize: '10px', color: trend.startsWith('+') ? '#4ade80' : '#f87171', marginTop: '5px' }}>
        {trend} <span style={{ color: '#64748b' }}>vs last month</span>
      </div>
    </div>
  </div>
);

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

export default BusinessKPIDashboard;
