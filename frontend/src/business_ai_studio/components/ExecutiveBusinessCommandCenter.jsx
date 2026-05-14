import React from 'react';

const ExecutiveBusinessCommandCenter = ({ health, alerts, executive, kpis }) => {
  return (
    <div style={{ display: 'grid', gridTemplateColumns: 'repeat(3, 1fr)', gap: '20px' }}>
      {/* Top Row: Health & Stats */}
      <div className="card" style={cardStyle}>
        <h3 style={cardTitleStyle}>Business Health</h3>
        <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'center', height: '150px' }}>
          <div style={{ 
            width: '120px', 
            height: '120px', 
            borderRadius: '50%', 
            border: `8px solid ${health === 'STABLE' ? '#4ade80' : health === 'WARNING' ? '#fbbf24' : '#f87171'}`,
            display: 'flex',
            flexDirection: 'column',
            alignItems: 'center',
            justifyContent: 'center',
            boxShadow: `0 0 20px ${health === 'STABLE' ? 'rgba(74, 222, 128, 0.2)' : 'rgba(248, 113, 113, 0.2)'}`
          }}>
            <span style={{ fontSize: '24px', fontWeight: 'bold' }}>{health}</span>
            <span style={{ fontSize: '10px', color: '#94a3b8' }}>OVERALL STATUS</span>
          </div>
        </div>
      </div>

      <div className="card" style={cardStyle}>
        <h3 style={cardTitleStyle}>Active Revenue</h3>
        <div style={{ padding: '20px', textAlign: 'center' }}>
          <div style={{ fontSize: '36px', fontWeight: 'bold', color: '#38bdf8' }}>
            ₹{kpis.revenue?.toLocaleString() || '1.2Cr'}
          </div>
          <p style={{ color: '#94a3b8', fontSize: '12px' }}>Current Pipeline Value</p>
          <div style={{ marginTop: '15px', height: '8px', backgroundColor: 'rgba(255,255,255,0.1)', borderRadius: '4px' }}>
            <div style={{ width: '65%', height: '100%', backgroundColor: '#38bdf8', borderRadius: '4px' }}></div>
          </div>
          <p style={{ fontSize: '10px', color: '#64748b', marginTop: '5px' }}>65% of monthly target reached</p>
        </div>
      </div>

      <div className="card" style={cardStyle}>
        <h3 style={cardTitleStyle}>Conversion Rate</h3>
        <div style={{ padding: '20px', textAlign: 'center' }}>
          <div style={{ fontSize: '36px', fontWeight: 'bold', color: '#4ade80' }}>
            {kpis.conversion_rate || '24.5'}%
          </div>
          <p style={{ color: '#94a3b8', fontSize: '12px' }}>Lead-to-Project Conversion</p>
          <div style={{ marginTop: '15px', color: '#4ade80', fontSize: '14px' }}>
            ▲ 4.2% from last month
          </div>
        </div>
      </div>

      {/* Middle Row: Alerts & Trends */}
      <div className="card" style={{ ...cardStyle, gridColumn: 'span 2' }}>
        <h3 style={cardTitleStyle}>Executive Alerts & Anomalies</h3>
        <div style={{ padding: '10px' }}>
          {alerts.length > 0 ? (
            alerts.map((alert, idx) => (
              <div key={idx} style={{ 
                padding: '12px', 
                marginBottom: '10px', 
                backgroundColor: alert.severity === 'CRITICAL' ? 'rgba(248, 113, 113, 0.1)' : 'rgba(251, 191, 36, 0.1)',
                borderLeft: `4px solid ${alert.severity === 'CRITICAL' ? '#f87171' : '#fbbf24'}`,
                borderRadius: '4px'
              }}>
                <div style={{ display: 'flex', justifyContent: 'space-between' }}>
                  <span style={{ fontWeight: 'bold', fontSize: '14px' }}>{alert.title || alert.type}</span>
                  <span style={{ fontSize: '10px', color: '#94a3b8' }}>{new Date().toLocaleTimeString()}</span>
                </div>
                <p style={{ fontSize: '12px', color: '#cbd5e1', margin: '5px 0' }}>{alert.message || alert.details || 'System detected business anomaly.'}</p>
                {alert.action && <button style={{ fontSize: '10px', backgroundColor: 'rgba(255,255,255,0.1)', border: 'none', color: '#fff', padding: '2px 8px', borderRadius: '2px' }}>TAKE ACTION: {alert.action}</button>}
              </div>
            ))
          ) : (
            <p style={{ textAlign: 'center', color: '#64748b', padding: '20px' }}>No critical alerts currently active.</p>
          )}
        </div>
      </div>

      <div className="card" style={cardStyle}>
        <h3 style={cardTitleStyle}>Platform Performance</h3>
        <div style={{ padding: '15px' }}>
          <PlatformRow label="Instagram" value="82%" color="#e1306c" />
          <PlatformRow label="LinkedIn" value="65%" color="#0077b5" />
          <PlatformRow label="WhatsApp" value="94%" color="#25d366" />
          <PlatformRow label="Direct" value="48%" color="#38bdf8" />
        </div>
      </div>

      {/* Bottom Row: Forecasting */}
      <div className="card" style={{ ...cardStyle, gridColumn: 'span 3' }}>
        <h3 style={cardTitleStyle}>AI Revenue Forecasting (6 Months)</h3>
        <div style={{ height: '200px', display: 'flex', alignItems: 'flex-end', justifyContent: 'space-around', padding: '20px' }}>
          <ForecastBar month="May" val="40" />
          <ForecastBar month="Jun" val="55" />
          <ForecastBar month="Jul" val="70" />
          <ForecastBar month="Aug" val="65" />
          <ForecastBar month="Sep" val="85" />
          <ForecastBar month="Oct" val="110" highlight />
        </div>
      </div>
    </div>
  );
};

const PlatformRow = ({ label, value, color }) => (
  <div style={{ marginBottom: '12px' }}>
    <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: '12px', marginBottom: '4px' }}>
      <span>{label}</span>
      <span>{value}</span>
    </div>
    <div style={{ height: '4px', backgroundColor: 'rgba(255,255,255,0.05)', borderRadius: '2px' }}>
      <div style={{ width: value, height: '100%', backgroundColor: color, borderRadius: '2px' }}></div>
    </div>
  </div>
);

const ForecastBar = ({ month, val, highlight }) => (
  <div style={{ display: 'flex', flexDirection: 'column', alignItems: 'center', width: '40px' }}>
    <div style={{ 
      width: '100%', 
      height: `${val}%`, 
      backgroundColor: highlight ? '#38bdf8' : 'rgba(56, 189, 248, 0.3)', 
      borderRadius: '4px 4px 0 0',
      boxShadow: highlight ? '0 0 15px rgba(56, 189, 248, 0.4)' : 'none'
    }}></div>
    <span style={{ fontSize: '10px', marginTop: '10px', color: '#94a3b8' }}>{month}</span>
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

export default ExecutiveBusinessCommandCenter;
