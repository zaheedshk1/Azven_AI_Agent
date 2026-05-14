import React from 'react';

const ViolationItem = ({ violation }) => {
  const { severity, message, zone_id, rule_id } = violation;
  
  const severityColor = {
    CRITICAL: '#dc3545',
    WARNING: '#ffc107',
    INFO: '#17a2b8'
  }[severity] || '#6c757d';

  return (
    <div style={{
      borderLeft: `4px solid ${severityColor}`,
      backgroundColor: '#fff',
      padding: '10px',
      marginBottom: '8px',
      borderRadius: '0 4px 4px 0',
      boxShadow: '0 1px 2px rgba(0,0,0,0.05)'
    }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '4px' }}>
        <span style={{ fontSize: '10px', fontWeight: 'bold', color: severityColor }}>{severity}</span>
        <span style={{ fontSize: '10px', color: '#666' }}>{rule_id}</span>
      </div>
      <div style={{ fontSize: '12px', color: '#333', marginBottom: '4px' }}>{message}</div>
      <div style={{ fontSize: '10px', color: '#6c757d' }}>Affected Zone: {zone_id}</div>
    </div>
  );
};

const LiveCompliancePanel = ({ violations, loading }) => {
  return (
    <div style={{
      width: '300px',
      backgroundColor: '#f8f9fa',
      borderRight: '1px solid #dee2e6',
      display: 'flex',
      flexDirection: 'column',
      height: '100%'
    }}>
      <div style={{ padding: '16px', borderBottom: '1px solid #dee2e6', backgroundColor: '#fff' }}>
        <h3 style={{ margin: 0, fontSize: '16px', color: '#1a1a1a' }}>Real-Time Compliance</h3>
        <span style={{ fontSize: '12px', color: '#dc3545', fontWeight: violations.length > 0 ? 'bold' : 'normal' }}>
          {loading ? 'Validating...' : `${violations.length} violations detected`}
        </span>
      </div>
      
      <div style={{ flex: 1, overflowY: 'auto', padding: '16px' }}>
        {violations.length > 0 ? (
          violations.map((v, i) => <ViolationItem key={i} violation={v} />)
        ) : (
          !loading && (
            <div style={{ textAlign: 'center', marginTop: '40px', color: '#28a745' }}>
              <div style={{ fontSize: '24px', marginBottom: '10px' }}>✓</div>
              <p style={{ fontSize: '14px', fontWeight: 'bold' }}>Design Compliant</p>
              <p style={{ fontSize: '12px', color: '#6c757d' }}>No active violations found.</p>
            </div>
          )
        )}
      </div>
    </div>
  );
};

export default LiveCompliancePanel;
