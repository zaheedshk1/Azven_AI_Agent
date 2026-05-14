import React from 'react';

const ConflictResolutionPanel = ({ sessionId }) => {
  const mockConflicts = [
    { id: 'CF_001', agents: ['ComplianceAI', 'InteriorAI'], desc: 'Clearance violation vs Sofa placement', severity: 'CRITICAL' },
  ];

  return (
    <div className="bg-gray-800 p-4 rounded border border-gray-700">
      <h3 className="text-lg font-semibold mb-2">Conflicts</h3>
      <div className="space-y-2">
        {mockConflicts.map(conflict => (
          <div key={conflict.id} className="p-2 bg-red-900/30 border border-red-700 rounded">
            <div className="flex justify-between items-start">
              <span className="text-xs font-bold text-red-400">{conflict.severity}</span>
              <span className="text-xs text-gray-400">{conflict.id}</span>
            </div>
            <p className="text-sm mt-1">{conflict.desc}</p>
            <div className="text-[10px] text-gray-500 mt-1">Involved: {conflict.agents.join(', ')}</div>
          </div>
        ))}
      </div>
    </div>
  );
};

export default ConflictResolutionPanel;
