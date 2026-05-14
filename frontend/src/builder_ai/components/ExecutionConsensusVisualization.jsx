import React from 'react';

const ExecutionConsensusVisualization = ({ consensus }) => {
    return (
        <div className="bg-slate-900/40 border border-white/5 rounded-3xl p-8 h-full">
            <h3 className="text-xs font-black uppercase tracking-widest text-slate-500 mb-8 flex items-center gap-4">
                <span className="h-px w-8 bg-slate-800"></span>
                Active Change Consensus
            </h3>

            <div className="bg-slate-950/50 border border-white/5 rounded-2xl p-6 mb-8">
                <p className="text-[10px] text-slate-500 font-black uppercase tracking-widest mb-2">Current Proposal</p>
                <p className="text-sm font-bold text-white mb-4">Switch substrate to Moisture-Resistant Gypsum in Zone B</p>
                
                <div className="flex gap-2">
                    <span className="px-2 py-1 bg-indigo-500/20 text-indigo-400 text-[8px] font-black uppercase tracking-widest rounded">Interior AI Origin</span>
                    <span className="px-2 py-1 bg-orange-500/20 text-orange-400 text-[8px] font-black uppercase tracking-widest rounded">Cost Impact: +4%</span>
                </div>
            </div>

            <div className="space-y-4">
                {[
                    { agent: 'BUILDER', status: 'APPROVED', icon: '🏗️' },
                    { agent: 'BOQ', status: 'APPROVED', icon: '📊' },
                    { agent: 'CLIENT', status: 'PENDING', icon: '👤' },
                    { agent: 'COMPLIANCE', status: 'APPROVED', icon: '⚖️' }
                ].map((vote, idx) => (
                    <div key={idx} className="flex justify-between items-center p-4 bg-slate-800/30 rounded-xl border border-white/5">
                        <div className="flex items-center gap-4">
                            <span className="text-lg">{vote.icon}</span>
                            <span className="text-[10px] font-black uppercase tracking-widest text-slate-300">{vote.agent}</span>
                        </div>
                        <span className={`text-[9px] font-black uppercase tracking-widest ${
                            vote.status === 'APPROVED' ? 'text-emerald-400' : 'text-orange-400 animate-pulse'
                        }`}>
                            {vote.status}
                        </span>
                    </div>
                ))}
            </div>

            <div className="mt-8 pt-8 border-t border-white/5 flex gap-4">
                <button className="flex-1 py-3 bg-emerald-600 hover:bg-emerald-500 text-white text-[10px] font-black uppercase tracking-widest rounded-xl transition-all">
                    Approve Global Change
                </button>
                <button className="flex-1 py-3 bg-slate-800 hover:bg-red-600 text-white text-[10px] font-black uppercase tracking-widest rounded-xl transition-all">
                    Reject Proposal
                </button>
            </div>
        </div>
    );
};

export default ExecutionConsensusVisualization;
