import React from 'react';

const SharedReasoningPanel = ({ sessionId }) => {
  const mockReasoning = [
    { agent: 'ComplianceAI', logic: 'NBC Section 4.2 requires 1000mm clear path.', status: 'PASS' },
    { agent: 'InteriorAI', logic: 'Luxury layout prefers 1200mm for spatial feel.', status: 'INFO' },
    { agent: 'GeometryAI', logic: 'Current clear path is 850mm at bottleneck.', status: 'FAIL' },
  ];

  return (
    <div className="bg-gray-800 p-4 rounded border border-gray-700">
      <h3 className="text-lg font-semibold mb-2">Shared Reasoning</h3>
      <div className="space-y-2 max-h-48 overflow-y-auto pr-2">
        {mockReasoning.map((r, i) => (
          <div key={i} className="text-sm p-2 bg-gray-700 rounded border-l-4 border-blue-500">
            <div className="flex justify-between">
              <span className="font-bold text-blue-400">{r.agent}</span>
              <span className={`text-xs ${r.status === 'FAIL' ? 'text-red-400' : 'text-green-400'}`}>{r.status}</span>
            </div>
            <p className="text-gray-300 mt-1">{r.logic}</p>
          </div>
        ))}
      </div>
    </div>
  );
};

export default SharedReasoningPanel;
