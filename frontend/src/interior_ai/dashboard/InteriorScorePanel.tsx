import React from 'react';

interface ScoreProps {
    label: string;
    value: number;
    color: string;
}

const ScoreCard = ({ label, value, color }: ScoreProps) => (
    <div className="p-4 bg-white rounded-lg shadow-sm border border-gray-100">
        <div className="text-sm text-gray-500 mb-1">{label}</div>
        <div className="flex items-center">
            <div className="text-2xl font-bold mr-2">{value.toFixed(1)}</div>
            <div className="flex-1 h-2 bg-gray-100 rounded-full overflow-hidden">
                <div 
                    className={`h-full ${color}`} 
                    style={{ width: `${value}%` }}
                ></div>
            </div>
        </div>
    </div>
);

export const InteriorScorePanel = ({ scores }: { scores: any }) => {
    if (!scores) return <div>Loading scores...</div>;

    return (
        <div className="grid grid-cols-2 gap-4 mb-6">
            <ScoreCard label="Luxury" value={scores.luxury_score} color="bg-purple-500" />
            <ScoreCard label="Comfort" value={scores.comfort_score} color="bg-blue-500" />
            <ScoreCard label="Openness" value={scores.openness_score} color="bg-green-500" />
            <ScoreCard label="Ambience" value={scores.ambience_score} color="bg-orange-500" />
            <ScoreCard label="Circulation" value={scores.circulation_score} color="bg-cyan-500" />
            <ScoreCard label="Harmony" value={scores.harmony_score} color="bg-pink-500" />
            <div className="col-span-2">
                <ScoreCard label="Overall Design Score" value={scores.overall_score} color="bg-indigo-600" />
            </div>
        </div>
    );
};
