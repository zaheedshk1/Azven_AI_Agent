import React from 'react';

const AgentActivityPanel = ({ agents }) => {
  const mockAgents = [
    { id: 'GeometryAI', status: 'Idle', priority: 'HIGH' },
    { id: 'ComplianceAI', status: 'Processing', priority: 'CRITICAL' },
    { id: 'InteriorAI', status: 'Waiting', priority: 'MEDIUM' },
    { id: 'BOQAI', status: 'Idle', priority: 'HIGH' },
  ];

  return (
    <div className="bg-gray-800 p-4 rounded border border-gray-700">
      <h3 className="text-lg font-semibold mb-2">Active Agents</h3>
      <div className="grid grid-cols-2 md:grid-cols-4 gap-2">
        {(agents.length > 0 ? agents : mockAgents).map(agent => (
          <div key={agent.id} className="p-2 bg-gray-700 rounded text-center">
            <div className="text-xs text-gray-400">{agent.priority}</div>
            <div className="font-medium">{agent.id}</div>
            <div className={`text-xs ${agent.status === 'Processing' ? 'text-blue-400 animate-pulse' : 'text-green-400'}`}>
              ● {agent.status}
            </div>
          </div>
        ))}
      </div>
    </div>
  );
};

export default AgentActivityPanel;
