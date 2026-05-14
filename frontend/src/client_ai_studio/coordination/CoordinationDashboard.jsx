import React, { useState, useEffect } from 'react';
import MultiAgentActivityFeed from './MultiAgentActivityFeed';
import IntentPropagationTimeline from './IntentPropagationTimeline';
import ConflictResolutionPanel from './ConflictResolutionPanel';
import OptimizationScoringPanel from './OptimizationScoringPanel';

const CoordinationDashboard = ({ session_id, coordinationState }) => {
  const [activeTab, setActiveTab] = useState('feed');

  if (!coordinationState) {
    return <div style={{ padding: '20px', color: '#666' }}>Initializing Multi-Agent Coordination...</div>;
  }

  return (
    <div className="coordination-dashboard" style={{
      padding: '20px',
      backgroundColor: '#1a1a1a',
      borderRadius: '12px',
      color: 'white',
      height: '100%',
      display: 'flex',
      flexDirection: 'column'
    }}>
      <h2 style={{ margin: '0 0 20px 0', fontSize: '1.2rem', color: '#4dff4d' }}>Multi-Agent Coordination</h2>
      
      <div className="coordination-tabs" style={{ display: 'flex', gap: '10px', marginBottom: '20px' }}>
        {['feed', 'timeline', 'conflicts', 'optimization'].map(tab => (
          <button
            key={tab}
            onClick={() => setActiveTab(tab)}
            style={{
              padding: '8px 12px',
              backgroundColor: activeTab === tab ? '#333' : 'transparent',
              border: '1px solid #444',
              borderRadius: '6px',
              color: activeTab === tab ? '#4dff4d' : '#999',
              cursor: 'pointer',
              textTransform: 'capitalize'
            }}
          >
            {tab}
          </button>
        ))}
      </div>

      <div className="coordination-content" style={{ flex: 1, overflowY: 'auto' }}>
        {activeTab === 'feed' && <MultiAgentActivityFeed traces={coordinationState.traces} />}
        {activeTab === 'timeline' && <IntentPropagationTimeline intent={coordinationState.intent} />}
        {activeTab === 'conflicts' && <ConflictResolutionPanel conflicts={coordinationState.conflicts} />}
        {activeTab === 'optimization' && <OptimizationScoringPanel intent={coordinationState.intent} />}
      </div>
    </div>
  );
};

export default CoordinationDashboard;
