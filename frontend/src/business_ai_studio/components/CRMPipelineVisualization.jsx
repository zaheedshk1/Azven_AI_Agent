import React from 'react';

const CRMPipelineVisualization = ({ crm }) => {
  const { pipeline, leads } = crm;

  const stages = [
    { id: 'lead', label: 'New Leads', color: '#38bdf8' },
    { id: 'qualified', label: 'Qualified', color: '#818cf8' },
    { id: 'proposal', label: 'Proposal Sent', color: '#fbbf24' },
    { id: 'negotiation', label: 'Negotiation', color: '#f472b6' },
    { id: 'closed', label: 'Closed Won', color: '#4ade80' }
  ];

  return (
    <div style={{ display: 'flex', gap: '15px', height: '100%', overflowX: 'auto', paddingBottom: '20px' }}>
      {stages.map(stage => (
        <div key={stage.id} style={{ ...stageColumnStyle, borderTop: `4px solid ${stage.color}` }}>
          <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '15px' }}>
            <h4 style={{ fontSize: '12px', fontWeight: 'bold' }}>{stage.label}</h4>
            <span style={{ fontSize: '10px', backgroundColor: 'rgba(255,255,255,0.05)', padding: '2px 6px', borderRadius: '4px' }}>
              {leads.filter(l => l.stage === stage.id).length}
            </span>
          </div>

          <div style={{ display: 'flex', flexDirection: 'column', gap: '10px' }}>
            {leads.filter(l => l.stage === stage.id).map(lead => (
              <LeadCard key={lead.id} lead={lead} color={stage.color} />
            ))}
            
            {leads.filter(l => l.stage === stage.id).length === 0 && (
              <div style={{ textAlign: 'center', padding: '20px', fontSize: '10px', color: '#64748b', border: '1px dashed rgba(255,255,255,0.05)', borderRadius: '8px' }}>
                Empty Stage
              </div>
            )}
          </div>
        </div>
      ))}
    </div>
  );
};

const LeadCard = ({ lead, color }) => (
  <div style={{
    backgroundColor: 'rgba(30, 41, 59, 0.8)',
    padding: '12px',
    borderRadius: '8px',
    border: '1px solid rgba(255, 255, 255, 0.05)',
    cursor: 'grab',
    transition: 'transform 0.2s',
    ':hover': { transform: 'translateY(-2px)' }
  }}>
    <div style={{ fontSize: '12px', fontWeight: '600', marginBottom: '4px' }}>{lead.name}</div>
    <div style={{ fontSize: '10px', color: '#94a3b8', marginBottom: '8px' }}>{lead.project_type}</div>
    
    <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
      <div style={{ fontSize: '11px', fontWeight: 'bold', color: '#4ade80' }}>₹{lead.budget || '50L'}</div>
      <div style={{ 
        fontSize: '9px', 
        padding: '1px 5px', 
        backgroundColor: lead.score > 80 ? 'rgba(74, 222, 128, 0.1)' : 'rgba(251, 191, 36, 0.1)',
        color: lead.score > 80 ? '#4ade80' : '#fbbf24',
        borderRadius: '3px'
      }}>Score: {lead.score}%</div>
    </div>

    <div style={{ marginTop: '8px', display: 'flex', gap: '5px' }}>
      {lead.tags?.map(tag => (
        <span key={tag} style={{ fontSize: '8px', backgroundColor: 'rgba(255,255,255,0.05)', padding: '2px 4px', borderRadius: '2px' }}>{tag}</span>
      ))}
    </div>
  </div>
);

const stageColumnStyle = {
  minWidth: '250px',
  backgroundColor: 'rgba(15, 23, 42, 0.3)',
  borderRadius: '8px',
  padding: '15px',
  display: 'flex',
  flexDirection: 'column'
};

export default CRMPipelineVisualization;
