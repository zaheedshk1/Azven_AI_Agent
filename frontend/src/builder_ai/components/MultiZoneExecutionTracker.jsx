import React from 'react';

const MultiZoneExecutionTracker = ({ zones }) => {
    return (
        <div className="space-y-8">
            <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
                {zones?.zones?.map((zone) => (
                    <div key={zone.id} className="bg-slate-900/40 border border-white/5 rounded-3xl p-6 relative overflow-hidden group">
                        <div className="absolute -top-10 -right-10 w-40 h-40 bg-blue-500/5 blur-3xl rounded-full group-hover:bg-blue-500/10 transition-all"></div>
                        
                        <div className="flex justify-between items-center mb-6">
                            <h3 className="text-lg font-bold text-white">{zone.name}</h3>
                            <span className="text-2xl font-black text-blue-500 font-mono">{zone.completion}%</span>
                        </div>

                        <div className="w-full bg-slate-800 h-2 rounded-full mb-8 overflow-hidden">
                            <div 
                                className="h-full bg-gradient-to-r from-blue-600 to-indigo-500 transition-all duration-1000" 
                                style={{ width: `${zone.completion}%` }}
                            ></div>
                        </div>

                        <div className="grid grid-cols-2 gap-4">
                            <div className="p-4 bg-slate-800/30 rounded-xl border border-white/5">
                                <p className="text-[8px] font-black uppercase tracking-widest text-slate-500 mb-1">Active Trades</p>
                                <p className="text-xs text-white font-bold">Civil, MEP</p>
                            </div>
                            <div className="p-4 bg-slate-800/30 rounded-xl border border-white/5">
                                <p className="text-[8px] font-black uppercase tracking-widest text-slate-500 mb-1">Risk Level</p>
                                <p className="text-xs text-emerald-400 font-bold uppercase">Low</p>
                            </div>
                        </div>

                        <div className="mt-6 pt-6 border-t border-white/5">
                            <h4 className="text-[10px] font-black uppercase tracking-widest text-slate-500 mb-3">Live Zone Events</h4>
                            <div className="space-y-2">
                                <div className="flex items-center gap-2 text-[10px] text-slate-300">
                                    <span className="w-1 h-1 bg-emerald-500 rounded-full"></span>
                                    <span>Material staging completed for Zone {zone.id}</span>
                                </div>
                                <div className="flex items-center gap-2 text-[10px] text-slate-300">
                                    <span className="w-1 h-1 bg-blue-500 rounded-full"></span>
                                    <span>Crew check-in at 08:30 AM</span>
                                </div>
                            </div>
                        </div>
                    </div>
                ))}
            </div>

            <section className="bg-slate-950 border border-white/5 rounded-3xl p-8">
                <h3 className="text-xs font-black uppercase tracking-[0.3em] text-slate-500 mb-8 flex items-center gap-4">
                    <span className="h-px w-8 bg-slate-800"></span>
                    Zone-Trade Matrix
                </h3>
                <div className="overflow-x-auto">
                    <table className="w-full text-left">
                        <thead>
                            <tr className="border-b border-slate-800">
                                <th className="pb-4 text-[10px] font-black uppercase tracking-widest text-slate-400">Zone</th>
                                <th className="pb-4 text-[10px] font-black uppercase tracking-widest text-slate-400">Civil</th>
                                <th className="pb-4 text-[10px] font-black uppercase tracking-widest text-slate-400">MEP</th>
                                <th className="pb-4 text-[10px] font-black uppercase tracking-widest text-slate-400">Finishes</th>
                            </tr>
                        </thead>
                        <tbody className="divide-y divide-slate-800/50 text-[10px]">
                            {zones?.zones?.map((zone) => (
                                <tr key={zone.id} className="hover:bg-slate-900/50 transition-colors">
                                    <td className="py-4 font-bold text-white">{zone.name}</td>
                                    <td className="py-4 text-emerald-400">Active</td>
                                    <td className="py-4 text-blue-400">Staged</td>
                                    <td className="py-4 text-slate-600">Pending</td>
                                </tr>
                            ))}
                        </tbody>
                    </table>
                </div>
            </section>
        </div>
    );
};

export default MultiZoneExecutionTracker;
