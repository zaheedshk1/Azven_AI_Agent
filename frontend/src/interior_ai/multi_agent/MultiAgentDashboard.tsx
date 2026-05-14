import React, { useState, useEffect } from 'react';
import AgentActivityPanel from './AgentActivityPanel';
import ConflictResolutionPanel from './ConflictResolutionPanel';
import SharedReasoningPanel from './SharedReasoningPanel';
import ConsensusPanel from './ConsensusPanel';
import RecommendationMergePanel from './RecommendationMergePanel';
import CoordinationTimeline from './CoordinationTimeline';

const MultiAgentDashboard = ({ sessionId }) => {
  const [sessionData, setSessionData] = useState(null);
  const [activeAgents, setActiveAgents] = useState([]);

  useEffect(() => {
    // Mock fetching initial data
    const fetchData = async () => {
      // In real implementation, fetch from /interior/multi-agent/session/{sessionId}
      setSessionData({
        status: "Active",
        lastUpdate: new Date().toLocaleTimeString()
      });
    };
    fetchData();
  }, [sessionId]);

  return (
    <div className="p-4 bg-gray-900 text-white rounded-lg shadow-xl">
      <h2 className="text-2xl font-bold mb-4 border-b border-gray-700 pb-2">
        Unified Multi-Agent Coordination
      </h2>
      
      <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
        <div className="md:col-span-2 space-y-4">
          <AgentActivityPanel agents={activeAgents} />
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            <ConflictResolutionPanel sessionId={sessionId} />
            <ConsensusPanel sessionId={sessionId} />
          </div>
          <SharedReasoningPanel sessionId={sessionId} />
        </div>
        
        <div className="space-y-4">
          <RecommendationMergePanel sessionId={sessionId} />
          <CoordinationTimeline sessionId={sessionId} />
        </div>
      </div>
    </div>
  );
};

export default MultiAgentDashboard;
