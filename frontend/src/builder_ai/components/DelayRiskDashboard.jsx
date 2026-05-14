import React from 'react';

const DelayRiskDashboard = ({ alerts, progress }) => {
    return (
        <div className="space-y-8">
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
                {[
                    { label: 'Critical Path Risk', value: '15%', color: 'text-emerald-400' },
                    { label: 'Workforce Bottlenecks', value: 'High', color: 'text-orange-400' },
                    { label: 'Material Lead Time', value: '4 days', color: 'text-blue-400' },
                    { label: 'Weather Impact', value: 'Low', color: 'text-emerald-400' }
                ].map((stat, idx) => (
                    <div key={idx} className="bg-slate-900/40 border border-white/5 rounded-2xl p-6">
                        <p className="text-[10px] font-black uppercase tracking-widest text-slate-500 mb-2">{stat.label}</p>
                        <p className={`text-2xl font-black ${stat.color}`}>{stat.value}</p>
                    </div>
                ))}
            </div>

            <section className="bg-slate-900/40 border border-white/5 rounded-3xl p-8 relative overflow-hidden">
                <div className="absolute top-0 right-0 w-1/2 h-full bg-red-500/5 blur-[120px] pointer-events-none"></div>
                <h3 className="text-xs font-black uppercase tracking-widest text-red-500 mb-8 flex items-center gap-3">
                    <span className="w-2 h-2 bg-red-500 rounded-full animate-pulse"></span>
                    High-Probability Risk Propagation
                </h3>
                
                <div className="space-y-4">
                    {alerts?.alerts?.map((alert) => (
                        <div key={alert.id} className="bg-slate-950/50 border border-red-500/10 rounded-2xl p-6 hover:border-red-500/30 transition-all">
                            <div className="flex justify-between items-start mb-4">
                                <p className="text-sm font-bold text-white">{alert.message}</p>
                                <span className="text-[8px] font-black uppercase tracking-widest bg-red-500 text-white px-2 py-1 rounded">
                                    {alert.severity}
                                </span>
                            </div>
                            <div className="flex items-center gap-6 text-[10px]">
                                <span className="text-slate-500 font-black uppercase tracking-tighter">Impact: <span className="text-red-400">48h Schedule Slip</span></span>
                                <span className="text-slate-500 font-black uppercase tracking-tighter">Confidence: <span className="text-slate-300">89%</span></span>
                            </div>
                        </div>
                    ))}
                </div>
            </section>

            <div className="bg-emerald-600/5 border border-emerald-500/10 rounded-2xl p-6">
                <h4 className="text-xs font-black uppercase tracking-widest text-emerald-400 mb-4 flex items-center gap-2">
                    <span className="w-1.5 h-1.5 bg-emerald-500 rounded-full"></span>
                    AI Mitigation Strategy
                </h4>
                <p className="text-xs text-slate-300 leading-relaxed">
                    Automated rescheduling of non-critical finishing activities to prioritize structural curing. 
                    Impact: Reduces total project delay from <span className="text-red-400">5 days</span> to <span className="text-emerald-400">1 day</span>.
                </p>
                <button className="mt-4 px-6 py-2 bg-emerald-600 hover:bg-emerald-500 text-white text-[10px] font-black uppercase tracking-widest rounded-lg transition-all shadow-[0_0_20px_rgba(16,185,129,0.3)]">
                    Execute Mitigation Plan
                </button>
            </div>
        </div>
    );
};

export default DelayRiskDashboard;
