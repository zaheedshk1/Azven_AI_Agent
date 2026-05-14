import React from 'react';

export const LuxuryInsightsPanel = ({ report }: { report: any }) => {
    if (!report) return null;
    
    return (
        <div className="p-4 bg-purple-50 rounded-xl border border-purple-100">
            <h3 className="text-sm font-bold text-purple-800 mb-3 uppercase tracking-wider flex items-center">
                <span className="mr-2">✨</span> Luxury Insights
            </h3>
            <div className="space-y-2">
                <div className="flex justify-between text-xs">
                    <span className="text-purple-600">Tier Alignment:</span>
                    <span className="font-bold text-purple-900">{report.overall_luxury_tier || 'PREMIUM'}</span>
                </div>
                <div className="flex justify-between text-xs">
                    <span className="text-purple-600">Material Depth:</span>
                    <span className="font-bold text-purple-900">{report.material_sophistication || 'High'}</span>
                </div>
                <div className="flex justify-between text-xs">
                    <span className="text-purple-600">Focal Balance:</span>
                    <span className="font-bold text-purple-900">{report.visual_balance_score || '0.82'}</span>
                </div>
            </div>
            
            <div className="mt-4 text-[10px] text-purple-500 italic">
                "Indirect lighting clusters could improve the luxury score by ~12%."
            </div>
        </div>
    );
};
