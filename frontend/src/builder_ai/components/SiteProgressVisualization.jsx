import React from 'react';

const SiteProgressVisualization = ({ data }) => {
    const floorProgress = data?.floor_progress || [
        { floor: 'Ground Floor', progress: 85, status: 'STABLE' },
        { floor: 'First Floor', progress: 62, status: 'WARNING' },
        { floor: 'Second Floor', progress: 45, status: 'STABLE' },
        { floor: 'Terrace', progress: 10, status: 'STABLE' }
    ];

    return (
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4 py-4">
            {floorProgress.map((f, i) => (
                <div key={i} className="bg-slate-800/40 border border-slate-700/50 p-4 rounded-xl relative overflow-hidden group hover:border-blue-500/30 transition-all">
                    <div className="flex justify-between items-start mb-3 relative z-10">
                        <span className="text-xs font-bold text-slate-400 uppercase tracking-tighter">{f.floor}</span>
                        <span className={`text-[10px] font-black px-2 py-0.5 rounded-full ${
                            f.status === 'WARNING' ? 'bg-orange-500/20 text-orange-400' : 'bg-emerald-500/20 text-emerald-400'
                        }`}>
                            {f.status}
                        </span>
                    </div>
                    
                    <div className="flex items-end gap-2 relative z-10">
                        <span className="text-3xl font-black text-white">{f.progress}%</span>
                        <span className="text-[10px] text-slate-500 mb-1.5 uppercase font-bold">Complete</span>
                    </div>

                    <div className="w-full h-1 bg-slate-700 rounded-full mt-4 overflow-hidden relative z-10">
                        <div 
                            className={`h-full transition-all duration-1000 ease-out ${
                                f.status === 'WARNING' ? 'bg-orange-500' : 'bg-blue-500'
                            }`}
                            style={{ width: `${f.progress}%` }}
                        ></div>
                    </div>

                    {/* Decorative Background Element */}
                    <div className="absolute -right-2 -bottom-4 text-8xl font-black opacity-[0.03] italic group-hover:opacity-[0.06] transition-opacity pointer-events-none">
                        {i + 1}
                    </div>
                </div>
            ))}
        </div>
    );
};

export default SiteProgressVisualization;
