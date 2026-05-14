import React from 'react';

const PresentationBuilder = () => {
  return (
    <div style={{ display: 'grid', gridTemplateColumns: '1fr 250px', gap: '20px', height: '100%' }}>
      <div className="card" style={cardStyle}>
        <h3 style={cardTitleStyle}>Presentation Editor</h3>
        <div style={{ padding: '40px', display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', height: '400px' }}>
           <div style={{ 
             width: '80%', 
             height: '250px', 
             backgroundColor: 'rgba(255,255,255,0.02)', 
             border: '1px solid rgba(255,255,255,0.1)',
             borderRadius: '4px',
             display: 'flex',
             flexDirection: 'column',
             alignItems: 'center',
             justifyContent: 'center',
             position: 'relative'
           }}>
              <h2 style={{ fontSize: '24px', color: '#38bdf8' }}>Emerald Heights - Executive Summary</h2>
              <p style={{ fontSize: '14px', color: '#94a3b8' }}>A New Era of Luxury Living in Hyderabad</p>
              <div style={{ position: 'absolute', bottom: '20px', right: '20px', fontSize: '10px' }}>Slide 1 of 12</div>
           </div>
           <div style={{ marginTop: '30px', display: 'flex', gap: '15px' }}>
              <button style={toolBtnStyle}>Add Text</button>
              <button style={toolBtnStyle}>Add Image</button>
              <button style={toolBtnStyle}>Add KPI Chart</button>
              <button style={{ ...toolBtnStyle, backgroundColor: '#38bdf8', color: '#0f172a' }}>AI Regenerate Slide</button>
           </div>
        </div>
      </div>

      <div style={{ display: 'flex', flexDirection: 'column', gap: '20px' }}>
        <div className="card" style={cardStyle}>
          <h3 style={cardTitleStyle}>Slide Navigator</h3>
          <div style={{ padding: '10px', display: 'flex', flexDirection: 'column', gap: '8px' }}>
            <SlideThumb active index={1} title="Title Slide" />
            <SlideThumb index={2} title="Market Analysis" />
            <SlideThumb index={3} title="Project Overview" />
            <SlideThumb index={4} title="Financial Projections" />
            <SlideThumb index={5} title="Timeline" />
          </div>
        </div>
        <button style={exportBtnStyle}>Export to PDF / PPTX</button>
      </div>
    </div>
  );
};

const SlideThumb = ({ active, index, title }) => (
  <div style={{
    padding: '8px',
    backgroundColor: active ? 'rgba(56, 189, 248, 0.1)' : 'rgba(255,255,255,0.02)',
    border: active ? '1px solid #38bdf8' : '1px solid rgba(255,255,255,0.05)',
    borderRadius: '4px',
    fontSize: '10px',
    cursor: 'pointer'
  }}>
    <span style={{ color: '#64748b', marginRight: '5px' }}>{index}.</span> {title}
  </div>
);

const toolBtnStyle = {
  padding: '8px 15px',
  backgroundColor: 'rgba(255,255,255,0.05)',
  border: '1px solid rgba(255,255,255,0.1)',
  color: '#cbd5e1',
  borderRadius: '4px',
  fontSize: '12px',
  cursor: 'pointer'
};

const exportBtnStyle = {
  width: '100%',
  padding: '12px',
  backgroundColor: '#4ade80',
  border: 'none',
  borderRadius: '6px',
  color: '#0f172a',
  fontWeight: 'bold',
  cursor: 'pointer'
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

export default PresentationBuilder;
