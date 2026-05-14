import React from 'react';

const AgentSynchronizationPanel = ({ agents }) => {
    return (
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
            {['ARCHITECTURAL', 'VENDOR', 'CLIENT', 'INTERIOR', 'PROCUREMENT', 'COMPLIANCE'].map((agent) => (
                <div key={agent} className="bg-slate-900/40 border border-white/5 rounded-3xl p-6 hover:border-blue-500/20 transition-all group">
                    <div className="flex justify-between items-start mb-6">
                        <div>
                            <h4 className="text-xs font-black uppercase tracking-widest text-slate-400 group-hover:text-white transition-colors">{agent}</h4>
                            <p className="text-[9px] text-blue-500 font-bold uppercase mt-1 tracking-tighter">Sync Active</p>
                        </div>
                        <div className="w-8 h-8 rounded-lg bg-blue-500/10 border border-blue-500/20 flex items-center justify-center text-xs">
                            {agent[0]}
                        </div>
                    </div>

                    <div className="space-y-4">
                        <div className="flex justify-between items-center text-[10px]">
                            <span className="text-slate-500">Latency</span>
                            <span className="text-emerald-400 font-mono">24ms</span>
                        </div>
                        <div className="flex justify-between items-center text-[10px]">
                            <span className="text-slate-500">Event Throughput</span>
                            <span className="text-white font-mono">1.2k/hr</span>
                        </div>
                        <div className="w-full bg-slate-800 h-1 rounded-full overflow-hidden">
                            <div className="h-full bg-blue-500 w-[92%] animate-pulse"></div>
                        </div>
                    </div>

                    <button className="mt-6 w-full py-2 bg-slate-800/50 hover:bg-blue-600 transition-all rounded-xl text-[9px] font-black uppercase tracking-widest text-slate-400 hover:text-white">
                        Force Re-Sync
                    </button>
                </div>
            ))}
        </div>
    );
};

export default AgentSynchronizationPanel;
