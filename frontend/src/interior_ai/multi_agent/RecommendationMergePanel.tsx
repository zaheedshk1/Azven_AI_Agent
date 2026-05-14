import React from 'react';

const RecommendationMergePanel = ({ sessionId }) => {
  const mockRecs = [
    { source: 'SpatialAI', text: 'Increase corridor width to 1200mm', priority: 'HIGH' },
    { source: 'BOQAI', text: 'Use MDF instead of Plywood for wardrobes', priority: 'MEDIUM' },
    { source: 'InteriorAI', text: 'Add cove lighting in Master Bedroom', priority: 'LOW' },
  ];

  return (
    <div className="bg-gray-800 p-4 rounded border border-gray-700 h-full">
      <h3 className="text-lg font-semibold mb-2">Merged Recommendations</h3>
      <div className="space-y-3">
        {mockRecs.map((rec, i) => (
          <div key={i} className="p-2 bg-gray-700 rounded border-l-4 border-yellow-500">
            <div className="flex justify-between items-center">
              <span className="text-[10px] bg-gray-600 px-1 rounded text-gray-300">{rec.source}</span>
              <span className="text-[10px] font-bold text-yellow-500">{rec.priority}</span>
            </div>
            <p className="text-sm mt-1 text-gray-200">{rec.text}</p>
          </div>
        ))}
      </div>
    </div>
  );
};

export default RecommendationMergePanel;
