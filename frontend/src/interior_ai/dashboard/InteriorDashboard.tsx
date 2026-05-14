import React, { useState, useEffect } from 'react';
import { InteriorScorePanel } from './InteriorScorePanel';
import { RecommendationFeed } from './RecommendationFeed';
import { useInteriorRecommendations } from '../hooks/useInteriorRecommendations';
import { useInteriorScores } from '../hooks/useInteriorScores';
import { InteriorAiSocket } from '../websocket/interior_ai_socket';

export const InteriorDashboard = ({ projectId, sessionId, roomState, budgetTier }: any) => {
    const { recommendations, loading: recsLoading } = useInteriorRecommendations(roomState, budgetTier);
    const { scores, loading: scoresLoading } = useInteriorScores(roomState, budgetTier);
    const [liveUpdates, setLiveUpdates] = useState<any[]>([]);

    useEffect(() => {
        if (sessionId) {
            const socket = new InteriorAiSocket(sessionId, (data) => {
                if (data.type === 'ANALYSIS_UPDATE') {
                    setLiveUpdates(prev => [data.data, ...prev].slice(0, 5));
                }
            });
            socket.connect();
            return () => socket.disconnect();
        }
    }, [sessionId]);

    return (
        <div className="flex flex-col h-full bg-gray-50 p-6">
            <header className="flex justify-between items-center mb-6">
                <h1 className="text-2xl font-bold text-gray-800">Interior AI Studio</h1>
                <div className="flex items-center space-x-2">
                    <span className="w-2 h-2 bg-green-500 rounded-full animate-pulse"></span>
                    <span className="text-sm text-gray-500 font-medium uppercase tracking-wider">Live System Active</span>
                </div>
            </header>

            <div className="grid grid-cols-12 gap-6 flex-1">
                {/* Left Panel: Scores & Insights */}
                <div className="col-span-12 lg:col-span-4 space-y-6">
                    <section className="bg-white p-4 rounded-xl shadow-sm border border-gray-100">
                        <h2 className="text-lg font-semibold mb-4 flex items-center">
                            <span className="mr-2">📊</span> Design Scores
                        </h2>
                        <InteriorScorePanel scores={scores} />
                    </section>
                    
                    <section className="bg-white p-4 rounded-xl shadow-sm border border-gray-100">
                        <h2 className="text-lg font-semibold mb-4">Budget Insights</h2>
                        <div className="text-sm text-gray-600">
                            Current Tier: <span className="font-bold text-indigo-600">{budgetTier}</span>
                        </div>
                        {/* Placeholder for more budget detail */}
                    </section>
                </div>

                {/* Right Panel: Recommendations & Live Feed */}
                <div className="col-span-12 lg:col-span-8 space-y-6 flex flex-col">
                    <section className="bg-white p-4 rounded-xl shadow-sm border border-gray-100 flex-1 overflow-hidden flex flex-col">
                        <RecommendationFeed recommendations={recommendations} />
                    </section>
                    
                    {liveUpdates.length > 0 && (
                        <section className="bg-gray-800 text-white p-4 rounded-xl shadow-lg border border-gray-700">
                            <h3 className="text-xs font-bold uppercase tracking-widest text-gray-400 mb-2">Live Studio Console</h3>
                            <div className="font-mono text-[11px] space-y-1">
                                {liveUpdates.map((update, idx) => (
                                    <div key={idx} className="opacity-80">
                                        [{new Date().toLocaleTimeString()}] Analysis completed for {update.room_id || 'Room'}
                                    </div>
                                ))}
                            </div>
                        </section>
                    )}
                </div>
            </div>
        </div>
    );
};
