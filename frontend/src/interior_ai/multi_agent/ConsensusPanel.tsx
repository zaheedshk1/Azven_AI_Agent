import React from 'react';

const ConsensusPanel = ({ sessionId }) => {
  return (
    <div className="bg-gray-800 p-4 rounded border border-gray-700">
      <h3 className="text-lg font-semibold mb-2">Design Consensus</h3>
      <div className="p-3 bg-green-900/20 border border-green-700 rounded text-center">
        <div className="text-xl font-bold text-green-400">88.5%</div>
        <div className="text-xs text-gray-400">Optimization Score</div>
        <p className="text-sm mt-3 italic text-gray-300">
          "Move sofa by 300mm to satisfy both luxury and compliance."
        </p>
        <div className="mt-4 space-y-1">
          <div className="flex justify-between text-xs">
            <span>Circulation</span>
            <span className="text-green-400">+18%</span>
          </div>
          <div className="flex justify-between text-xs">
            <span>Luxury</span>
            <span className="text-green-400">+6%</span>
          </div>
        </div>
      </div>
    </div>
  );
};

export default ConsensusPanel;
