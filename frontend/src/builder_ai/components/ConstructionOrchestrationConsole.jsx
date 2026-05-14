import React from 'react';

const ConstructionOrchestrationConsole = ({ activity }) => {
    return (
        <div className="bg-slate-900/40 border border-white/5 rounded-3xl p-8 h-full flex flex-col">
            <h3 className="text-xs font-black uppercase tracking-widest text-slate-500 mb-8 flex items-center gap-4">
                <span className="h-px w-8 bg-slate-800"></span>
                Multi-Agent Orchestration Engine
            </h3>

            <div className="flex-1 space-y-4 overflow-y-auto pr-2">
                {[
                    { type: 'SYNC', msg: 'Propagating Structural Phase update to Procurement AI', agent: 'BUILDER' },
                    { type: 'ADAPT', msg: 'Interior AI requesting finish update in Zone A', agent: 'INTERIOR' },
                    { type: 'BLOCK', msg: 'Compliance AI blocking Electrial-Rough-In in Zone C', agent: 'COMPLIANCE' },
                    { type: 'RESOLVE', msg: 'Scheduling conflict resolved between Civil and MEP trades', agent: 'ORCHESTRATOR' }
                ].map((item, idx) => (
                    <div key={idx} className="p-4 bg-slate-950/40 border-l-2 border-blue-500 rounded-r-xl group hover:bg-slate-900/60 transition-all">
                        <div className="flex justify-between items-center mb-2">
                            <span className="text-[8px] font-black uppercase tracking-[0.2em] text-blue-400">{item.type}</span>
                            <span className="text-[8px] font-bold text-slate-600 uppercase">{item.agent}</span>
                        </div>
                        <p className="text-[11px] text-slate-300 group-hover:text-white transition-colors">{item.msg}</p>
                    </div>
                ))}
            </div>

            <div className="mt-8">
                <div className="relative">
                    <input 
                        type="text" 
                        placeholder="Issue cross-agent command..."
                        className="w-full bg-slate-950 border border-white/10 rounded-xl px-5 py-4 text-xs text-white placeholder:text-slate-600 focus:outline-none focus:border-blue-500/50 transition-all"
                    />
                    <button className="absolute right-3 top-1/2 -translate-y-1/2 px-4 py-1.5 bg-blue-600 text-white text-[10px] font-black uppercase tracking-widest rounded-lg">
                        Execute
                    </button>
                </div>
            </div>
        </div>
    );
};

export default ConstructionOrchestrationConsole;
