import React, { useState } from 'react';

const ClientCommunicationCenter = () => {
  const [selectedClient, setSelectedClient] = useState('Rajesh Kumar');

  return (
    <div style={{ display: 'grid', gridTemplateColumns: '250px 1fr', gap: '20px', height: '100%' }}>
      {/* Client List */}
      <div className="card" style={cardStyle}>
        <h3 style={cardTitleStyle}>Active Conversations</h3>
        <div style={{ padding: '10px' }}>
          <ClientItem name="Rajesh Kumar" status="Online" active={selectedClient === 'Rajesh Kumar'} onClick={() => setSelectedClient('Rajesh Kumar')} />
          <ClientItem name="Anita Sharma" status="Last seen 2h ago" active={selectedClient === 'Anita Sharma'} onClick={() => setSelectedClient('Anita Sharma')} />
          <ClientItem name="Suresh Gupta" status="Away" active={selectedClient === 'Suresh Gupta'} onClick={() => setSelectedClient('Suresh Gupta')} />
          <ClientItem name="Vikram Singh" status="Offline" active={selectedClient === 'Vikram Singh'} onClick={() => setSelectedClient('Vikram Singh')} />
        </div>
      </div>

      {/* Chat / Timeline Area */}
      <div style={{ display: 'flex', flexDirection: 'column', gap: '20px' }}>
        <div className="card" style={{ ...cardStyle, flex: 1 }}>
          <h3 style={cardTitleStyle}>Conversation with {selectedClient}</h3>
          <div style={{ padding: '20px', display: 'flex', flexDirection: 'column', gap: '15px' }}>
            <Message type="received" text="Hi, I reviewed the latest floor plan. Looks good but the master bedroom seems a bit small." time="10:30 AM" />
            <Message type="sent" text="I'll adjust the dimensions and send a revised version shortly. Would you like to see a 3D visualization as well?" time="10:35 AM" />
            <Message type="ai" text="AI RECOMMENDATION: Suggesting a walk-in wardrobe optimization to maximize master bedroom space." time="10:36 AM" />
            <Message type="received" text="Yes, please send the 3D view." time="10:45 AM" />
          </div>
          <div style={{ padding: '20px', borderTop: '1px solid rgba(255,255,255,0.05)', display: 'flex', gap: '10px' }}>
            <input type="text" placeholder="Type a message..." style={chatInputStyle} />
            <button style={sendBtnStyle}>Send</button>
          </div>
        </div>

        <div className="card" style={cardStyle}>
          <h3 style={cardTitleStyle}>Communication Health & Sentiment</h3>
          <div style={{ padding: '15px', display: 'flex', gap: '30px' }}>
             <div style={{ flex: 1 }}>
                <div style={{ fontSize: '11px', color: '#94a3b8' }}>Client Sentiment</div>
                <div style={{ fontSize: '20px', fontWeight: 'bold', color: '#4ade80' }}>Positive</div>
             </div>
             <div style={{ flex: 1 }}>
                <div style={{ fontSize: '11px', color: '#94a3b8' }}>Avg. Response Time</div>
                <div style={{ fontSize: '20px', fontWeight: 'bold', color: '#38bdf8' }}>14 mins</div>
             </div>
             <div style={{ flex: 1 }}>
                <div style={{ fontSize: '11px', color: '#94a3b8' }}>Interaction Frequency</div>
                <div style={{ fontSize: '20px', fontWeight: 'bold', color: '#fbbf24' }}>High</div>
             </div>
          </div>
        </div>
      </div>
    </div>
  );
};

const ClientItem = ({ name, status, active, onClick }) => (
  <div onClick={onClick} style={{
    padding: '12px',
    borderRadius: '8px',
    backgroundColor: active ? 'rgba(56, 189, 248, 0.1)' : 'transparent',
    border: active ? '1px solid rgba(56, 189, 248, 0.2)' : '1px solid transparent',
    cursor: 'pointer',
    marginBottom: '5px'
  }}>
    <div style={{ fontSize: '12px', fontWeight: 'bold', color: active ? '#38bdf8' : '#cbd5e1' }}>{name}</div>
    <div style={{ fontSize: '10px', color: '#64748b' }}>{status}</div>
  </div>
);

const Message = ({ type, text, time }) => (
  <div style={{
    alignSelf: type === 'sent' ? 'flex-end' : 'flex-start',
    maxWidth: '70%',
    padding: '12px',
    borderRadius: '12px',
    backgroundColor: type === 'sent' ? '#38bdf8' : type === 'ai' ? 'rgba(251, 191, 36, 0.1)' : 'rgba(255,255,255,0.05)',
    color: type === 'sent' ? '#0f172a' : '#cbd5e1',
    border: type === 'ai' ? '1px dashed #fbbf24' : 'none',
    position: 'relative'
  }}>
    <div style={{ fontSize: '12px' }}>{text}</div>
    <div style={{ fontSize: '8px', marginTop: '5px', textAlign: 'right', opacity: 0.7 }}>{time}</div>
    {type === 'ai' && <div style={{ position: 'absolute', top: '-10px', left: '10px', fontSize: '8px', backgroundColor: '#fbbf24', color: '#000', padding: '1px 4px', borderRadius: '2px' }}>AI</div>}
  </div>
);

const chatInputStyle = {
  flex: 1,
  padding: '10px',
  backgroundColor: 'rgba(15, 23, 42, 0.5)',
  border: '1px solid rgba(255,255,255,0.1)',
  borderRadius: '6px',
  color: '#fff',
  fontSize: '13px'
};

const sendBtnStyle = {
  padding: '0 20px',
  backgroundColor: '#38bdf8',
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

export default ClientCommunicationCenter;
