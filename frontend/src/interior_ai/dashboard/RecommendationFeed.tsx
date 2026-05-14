import React from 'react';

export const RecommendationFeed = ({ recommendations }: { recommendations: any[] }) => {
    return (
        <div className="space-y-4 max-h-[600px] overflow-y-auto pr-2">
            <h3 className="text-lg font-semibold mb-2">AI Recommendations</h3>
            {recommendations.length === 0 ? (
                <div className="text-gray-500 italic">No recommendations yet. Start designing to get AI insights.</div>
            ) : (
                recommendations.map((rec) => (
                    <div 
                        key={rec.recommendation_id} 
                        className={`p-4 rounded-lg border ${
                            rec.priority === 'CRITICAL' ? 'bg-red-50 border-red-200' :
                            rec.priority === 'HIGH' ? 'bg-orange-50 border-orange-200' :
                            'bg-blue-50 border-blue-200'
                        }`}
                    >
                        <div className="flex justify-between items-start mb-2">
                            <span className="font-bold text-gray-800">{rec.title}</span>
                            <span className={`text-xs px-2 py-1 rounded font-semibold ${
                                rec.priority === 'CRITICAL' ? 'bg-red-200 text-red-800' :
                                rec.priority === 'HIGH' ? 'bg-orange-200 text-orange-800' :
                                'bg-blue-200 text-blue-800'
                            }`}>
                                {rec.priority}
                            </span>
                        </div>
                        <p className="text-sm text-gray-700 mb-3">{rec.description}</p>
                        
                        <div className="text-xs text-gray-500 space-y-1">
                            <div className="font-semibold uppercase">Impact</div>
                            <div className="flex flex-wrap gap-2">
                                {Object.entries(rec.impact_scores).map(([key, value]: [string, any]) => (
                                    <span key={key} className="bg-white px-2 py-0.5 rounded border border-gray-200">
                                        {key}: +{value}
                                    </span>
                                ))}
                            </div>
                        </div>
                        
                        {rec.reasoning_trace && rec.reasoning_trace.length > 0 && (
                            <div className="mt-3 pt-3 border-t border-gray-200/50">
                                <div className="text-[10px] text-gray-400 uppercase mb-1">Reasoning Trace</div>
                                <ul className="list-disc list-inside text-[11px] text-gray-500">
                                    {rec.reasoning_trace.map((step: string, idx: number) => (
                                        <li key={idx}>{step}</li>
                                    ))}
                                </ul>
                            </div>
                        )}
                    </div>
                ))
            )}
        </div>
    );
};
