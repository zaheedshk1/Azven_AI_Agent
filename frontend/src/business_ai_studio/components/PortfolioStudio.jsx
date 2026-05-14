import React from 'react';

const PortfolioStudio = () => {
  const projects = [
    { id: 1, name: 'Emerald Heights', category: 'Ultra-Luxury Residential', img: '🏙️' },
    { id: 2, name: 'Sky Villa', category: 'High-end Penthouse', img: '🏘️' },
    { id: 3, name: 'The Hub', category: 'Commercial Office', img: '🏢' }
  ];

  return (
    <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(280px, 1fr))', gap: '20px' }}>
      {projects.map(project => (
        <div key={project.id} className="card" style={cardStyle}>
          <div style={{ height: '150px', backgroundColor: 'rgba(255,255,255,0.02)', display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: '48px' }}>
            {project.img}
          </div>
          <div style={{ padding: '15px' }}>
            <div style={{ fontSize: '14px', fontWeight: 'bold' }}>{project.name}</div>
            <div style={{ fontSize: '11px', color: '#94a3b8', marginBottom: '10px' }}>{project.category}</div>
            <div style={{ display: 'flex', gap: '10px' }}>
               <button style={actionBtnStyle}>Edit Storyboard</button>
               <button style={actionBtnStyle}>AI Showcase Gen</button>
            </div>
          </div>
        </div>
      ))}
      <div className="card" style={{ ...cardStyle, display: 'flex', alignItems: 'center', justifyContent: 'center', border: '1px dashed #38bdf8', cursor: 'pointer' }}>
         <div style={{ textAlign: 'center', color: '#38bdf8' }}>
            <div style={{ fontSize: '24px' }}>+</div>
            <div style={{ fontSize: '12px' }}>Add New Project</div>
         </div>
      </div>
    </div>
  );
};

const actionBtnStyle = {
  flex: 1,
  fontSize: '10px',
  backgroundColor: 'rgba(255,255,255,0.05)',
  border: '1px solid rgba(255,255,255,0.1)',
  color: '#cbd5e1',
  padding: '6px',
  borderRadius: '4px',
  cursor: 'pointer'
};

const cardStyle = {
  backgroundColor: 'rgba(30, 41, 59, 0.5)',
  backdropFilter: 'blur(10px)',
  border: '1px solid rgba(255, 255, 255, 0.1)',
  borderRadius: '12px',
  overflow: 'hidden'
};

export default PortfolioStudio;
