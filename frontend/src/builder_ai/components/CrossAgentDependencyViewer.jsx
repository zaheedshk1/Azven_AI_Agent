import React from 'react';

const CrossAgentDependencyViewer = ({ dependencies }) => {
    return (
        <div className="bg-slate-900/40 border border-white/5 rounded-3xl p-8 overflow-hidden relative">
            <div className="absolute top-0 right-0 w-64 h-64 bg-indigo-500/5 blur-[100px] pointer-events-none"></div>
            
            <div className="space-y-8">
                {['Foundation Approval', 'Steel Procurement', 'Electrical Load Validation'].map((dep, idx) => (
                    <div key={idx} className="flex items-center gap-8 group">
                        <div className="flex flex-col items-center">
                            <div className={`w-8 h-8 rounded-full flex items-center justify-center text-[10px] font-black border ${
                                idx === 0 ? 'bg-emerald-500/20 border-emerald-500/50 text-emerald-400' :
                                idx === 1 ? 'bg-orange-500/20 border-orange-500/50 text-orange-400 animate-pulse' :
                                'bg-slate-800 border-white/10 text-slate-500'
                            }`}>
                                {idx + 1}
                            </div>
                            {idx !== 2 && <div className="w-px h-12 bg-slate-800 my-2"></div>}
                        </div>

                        <div className="flex-1 bg-slate-950/40 border border-white/5 rounded-2xl p-6 hover:border-blue-500/30 transition-all">
                            <div className="flex justify-between items-start mb-4">
                                <div>
                                    <h4 className="text-sm font-bold text-white">{dep}</h4>
                                    <p className="text-[9px] text-slate-500 uppercase font-black tracking-widest mt-1">
                                        Cross-Agent Dependency
                                    </p>
                                </div>
                                <span className={`px-2 py-1 rounded text-[8px] font-black uppercase tracking-widest ${
                                    idx === 0 ? 'bg-emerald-500/20 text-emerald-400' :
                                    idx === 1 ? 'bg-orange-500/20 text-orange-400' :
                                    'bg-slate-800 text-slate-500'
                                }`}>
                                    {idx === 0 ? 'Resolved' : idx === 1 ? 'In Progress' : 'Pending'}
                                </span>
                            </div>

                            <div className="flex gap-4">
                                <div className="flex items-center gap-2 px-3 py-1 bg-slate-800/50 rounded-lg text-[9px] text-slate-400">
                                    <span className="w-1.5 h-1.5 bg-blue-500 rounded-full"></span>
                                    ARCHITECTURAL
                                </div>
                                <div className="flex items-center gap-2 px-3 py-1 bg-slate-800/50 rounded-lg text-[9px] text-slate-400">
                                    <span className="w-1.5 h-1.5 bg-indigo-500 rounded-full"></span>
                                    BUILDER
                                </div>
                            </div>
                        </div>
                    </div>
                ))}
            </div>

            <div className="mt-12 p-6 bg-blue-600/5 border border-blue-500/10 rounded-2xl">
                <p className="text-[10px] text-blue-400 font-black uppercase tracking-widest mb-2">AI Dependency Insight</p>
                <p className="text-xs text-slate-300 leading-relaxed italic">
                    "Critical bottleneck identified: Steel Procurement (VENDOR) is blocking Structural Phase (BUILDER). AI suggests initiating alternative vendor consensus to recover 4 days."
                </p>
            </div>
        </div>
    );
};

export default CrossAgentDependencyViewer;
