import React from 'react';

const AIRecommendationPanel = ({ recommendations = [] }) => {
    return (
        <div className="space-y-4">
            {recommendations.length === 0 && (
                <div className="text-slate-500 text-xs py-4">No active recommendations.</div>
            )}
            {recommendations.map((rec, idx) => (
                <div key={idx} className="bg-blue-500/5 border border-blue-500/20 p-4 rounded-xl hover:border-blue-500/40 transition-colors">
                    <div className="flex justify-between items-center mb-2">
                        <span className="text-[10px] font-black uppercase text-blue-400 tracking-tighter">Recommendation</span>
                        {rec.priority === 'HIGH' && (
                            <span className="px-2 py-0.5 bg-red-500/20 text-red-400 text-[10px] rounded-full font-bold">CRITICAL</span>
                        )}
                    </div>
                    <p className="text-sm font-medium text-slate-200 mb-2">{rec.recommended_action || rec}</p>
                    <div className="text-[11px] text-slate-400 italic">
                        {rec.impact_description || "Optimizing for project velocity."}
                    </div>
                </div>
            ))}
        </div>
    );
};

export default AIRecommendationPanel;
