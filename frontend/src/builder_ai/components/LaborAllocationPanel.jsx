import React from 'react';

const LaborAllocationPanel = ({ contractors }) => {
    return (
        <div className="space-y-6">
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
                {contractors?.active_contractors?.map((contractor) => (
                    <div key={contractor.id} className="bg-slate-800/40 border border-white/5 rounded-2xl p-5 hover:border-blue-500/30 transition-all group">
                        <div className="flex justify-between items-start mb-4">
                            <div>
                                <h3 className="text-sm font-bold text-white group-hover:text-blue-400 transition-colors">{contractor.name}</h3>
                                <p className="text-[10px] text-slate-500 font-black uppercase tracking-widest">{contractor.trade}</p>
                            </div>
                            <span className={`px-2 py-1 rounded text-[8px] font-black uppercase tracking-tighter ${
                                contractor.status === 'ON_SITE' ? 'bg-emerald-500/20 text-emerald-400' : 'bg-orange-500/20 text-orange-400'
                            }`}>
                                {contractor.status}
                            </span>
                        </div>
                        
                        <div className="space-y-3">
                            <div className="flex justify-between items-center text-[10px]">
                                <span className="text-slate-400">Efficiency</span>
                                <span className="text-white font-mono">{(contractor.efficiency * 100).toFixed(0)}%</span>
                            </div>
                            <div className="w-full bg-slate-700/50 h-1.5 rounded-full overflow-hidden">
                                <div 
                                    className="h-full bg-blue-500 transition-all duration-1000" 
                                    style={{ width: `${contractor.efficiency * 100}%` }}
                                ></div>
                            </div>
                        </div>

                        <button className="mt-4 w-full py-2 bg-slate-700/30 hover:bg-blue-600/20 border border-white/5 hover:border-blue-500/30 rounded-lg text-[9px] font-black uppercase tracking-widest text-slate-400 hover:text-blue-400 transition-all">
                            Adjust Allocation
                        </button>
                    </div>
                ))}
            </div>

            <div className="bg-blue-600/5 border border-blue-500/10 rounded-2xl p-6">
                <h4 className="text-xs font-black uppercase tracking-widest text-blue-400 mb-4 flex items-center gap-2">
                    <span className="w-1.5 h-1.5 bg-blue-500 rounded-full"></span>
                    Workforce Optimization Insight
                </h4>
                <p className="text-xs text-slate-300 leading-relaxed italic">
                    "AI suggests reallocating 3 skilled workers from Structural to MEP Rough-in to mitigate a projected 48-hour delay in the critical path."
                </p>
            </div>
        </div>
    );
};

export default LaborAllocationPanel;
