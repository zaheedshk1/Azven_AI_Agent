import React from 'react';

const MultiAgentCoordinationDashboard = ({ data }) => {
    return (
        <div className="space-y-8 animate-in fade-in duration-700">
            <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
                <div className="bg-slate-900/40 border border-white/5 rounded-3xl p-8 relative overflow-hidden group">
                    <div className="absolute top-0 right-0 w-32 h-32 bg-blue-500/10 blur-3xl rounded-full"></div>
                    <p className="text-[10px] font-black uppercase tracking-widest text-slate-500 mb-2">Shared Context Status</p>
                    <p className="text-2xl font-black text-white">{data?.shared_context?.global_status}</p>
                    <p className="text-[10px] text-slate-400 mt-4 italic">Last synced: {data?.shared_context?.last_sync_timestamp}</p>
                </div>
                
                <div className="bg-slate-900/40 border border-white/5 rounded-3xl p-8">
                    <p className="text-[10px] font-black uppercase tracking-widest text-slate-500 mb-2">Active Agents</p>
                    <div className="flex flex-wrap gap-2 mt-4">
                        {data?.shared_context?.active_agents?.map((agent) => (
                            <span key={agent} className="px-3 py-1 bg-blue-500/10 border border-blue-500/30 rounded-full text-[9px] font-black text-blue-400 uppercase tracking-widest">
                                {agent}
                            </span>
                        ))}
                    </div>
                </div>

                <div className="bg-slate-900/40 border border-white/5 rounded-3xl p-8">
                    <p className="text-[10px] font-black uppercase tracking-widest text-slate-500 mb-2">Cross-Agent Risks</p>
                    <div className="mt-4 space-y-2">
                        {data?.cross_agent_risks?.map((risk, idx) => (
                            <div key={idx} className="flex justify-between items-center text-[10px]">
                                <span className="text-slate-300">{risk.risk}</span>
                                <span className="text-red-400 font-bold font-mono">{risk.severity}</span>
                            </div>
                        ))}
                    </div>
                </div>
            </div>

            <section className="bg-slate-900/40 border border-white/5 rounded-3xl p-8">
                <h3 className="text-xs font-black uppercase tracking-widest text-slate-500 mb-8 flex items-center gap-4">
                    <span className="h-px w-8 bg-slate-800"></span>
                    Live Agent Coordination Timeline
                </h3>
                
                <div className="space-y-6">
                    {data?.coordination_activity?.map((activity) => (
                        <div key={activity.id} className="flex items-center gap-6 group">
                            <span className="text-[10px] font-mono text-slate-600 group-hover:text-blue-500 transition-colors w-16">{activity.time}</span>
                            <div className="w-2 h-2 bg-slate-800 rounded-full group-hover:bg-blue-500 transition-colors"></div>
                            <div className="flex-1 p-4 bg-slate-950/50 border border-white/5 rounded-xl group-hover:border-blue-500/20 transition-all">
                                <p className="text-xs font-bold text-white mb-1">{activity.action}</p>
                                <p className="text-[9px] text-slate-500 uppercase font-black tracking-widest">Source: {activity.agent}</p>
                            </div>
                        </div>
                    ))}
                </div>
            </section>
        </div>
    );
};

export default MultiAgentCoordinationDashboard;
