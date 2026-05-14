import React from 'react';

const SiteLogisticsVisualization = ({ logistics }) => {
    const zones = [
        { id: 'L1', name: 'Lobby', occupancy: 85, status: 'CRITICAL', trades: ['Civil', 'Electrician'] },
        { id: 'K1', name: 'Kitchen', occupancy: 40, status: 'STABLE', trades: ['Plumbing'] },
        { id: 'B1', name: 'Bedroom 1', occupancy: 12, status: 'STABLE', trades: ['N/A'] },
        { id: 'S1', name: 'Staging Area', occupancy: 95, status: 'CRITICAL', trades: ['Logistics'] },
    ];

    const data = logistics || zones;

    return (
        <div className="grid grid-cols-2 gap-4">
            {data.map((zone) => (
                <div key={zone.id} className="bg-slate-900 border border-slate-800 p-4 rounded-xl relative overflow-hidden group">
                    <div className="flex justify-between items-start mb-4 relative z-10">
                        <div>
                            <h4 className="text-sm font-black text-slate-100 uppercase tracking-wider">{zone.name}</h4>
                            <div className="flex flex-wrap gap-1 mt-1">
                                {zone.trades.map((t, idx) => (
                                    <span key={idx} className="text-[8px] bg-slate-800 px-1.5 py-0.5 rounded text-slate-400 font-bold uppercase">{t}</span>
                                ))}
                            </div>
                        </div>
                        <span className={`text-[9px] font-black px-2 py-0.5 rounded-full ${
                            zone.status === 'CRITICAL' ? 'bg-red-500/20 text-red-400 border border-red-500/30' : 'bg-emerald-500/20 text-emerald-400 border border-emerald-500/30'
                        }`}>{zone.status}</span>
                    </div>

                    <div className="relative z-10">
                        <div className="flex justify-between text-[10px] font-bold text-slate-500 uppercase mb-1">
                            <span>Occupancy</span>
                            <span>{zone.occupancy}%</span>
                        </div>
                        <div className="w-full h-1.5 bg-slate-800 rounded-full overflow-hidden">
                            <div 
                                className={`h-full transition-all duration-1000 ${
                                    zone.occupancy > 80 ? 'bg-red-500' : zone.occupancy > 50 ? 'bg-orange-500' : 'bg-blue-500'
                                }`}
                                style={{ width: `${zone.occupancy}%` }}
                            ></div>
                        </div>
                    </div>

                    {/* Zone Heatmap Background Effect */}
                    <div className={`absolute inset-0 opacity-10 transition-opacity group-hover:opacity-20 ${
                        zone.occupancy > 80 ? 'bg-red-600' : zone.occupancy > 50 ? 'bg-orange-600' : 'bg-blue-600'
                    }`}></div>
                </div>
            ))}
        </div>
    );
};

export default SiteLogisticsVisualization;
