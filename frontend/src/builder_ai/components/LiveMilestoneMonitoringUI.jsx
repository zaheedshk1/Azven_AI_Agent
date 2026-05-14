import React from 'react';

const LiveMilestoneMonitoringUI = ({ timeline }) => {
    return (
        <div className="space-y-8">
            <div className="bg-slate-900/40 border border-white/5 rounded-3xl p-8">
                <h3 className="text-xs font-black uppercase tracking-widest text-slate-500 mb-8 flex items-center gap-4">
                    <span className="h-px w-8 bg-slate-800"></span>
                    Master Milestone Tracker
                </h3>

                <div className="space-y-12">
                    {timeline?.map((task, idx) => (
                        <div key={task.id} className="relative">
                            {/* Connector Line */}
                            {idx !== timeline.length - 1 && (
                                <div className="absolute left-[7px] top-6 w-0.5 h-16 bg-slate-800"></div>
                            )}
                            
                            <div className="flex items-start gap-6">
                                <div className={`w-4 h-4 rounded-full mt-1.5 z-10 ${
                                    task.status === 'COMPLETED' ? 'bg-emerald-500 shadow-[0_0_15px_rgba(16,185,129,0.5)]' :
                                    task.status === 'IN_PROGRESS' ? 'bg-blue-500 animate-pulse shadow-[0_0_15px_rgba(37,99,235,0.5)]' :
                                    'bg-slate-700'
                                }`}></div>
                                
                                <div className="flex-1">
                                    <div className="flex justify-between items-start mb-2">
                                        <div>
                                            <h4 className="text-sm font-bold text-white">{task.name}</h4>
                                            <p className="text-[10px] text-slate-500 font-black uppercase tracking-widest">{task.trade}</p>
                                        </div>
                                        <span className={`text-[10px] font-black uppercase tracking-tighter ${
                                            task.status === 'COMPLETED' ? 'text-emerald-400' :
                                            task.status === 'IN_PROGRESS' ? 'text-blue-400' :
                                            'text-slate-500'
                                        }`}>
                                            {task.status}
                                        </span>
                                    </div>
                                    
                                    <div className="flex gap-4 text-[9px] font-black uppercase tracking-widest text-slate-500">
                                        <span>Start: <span className="text-slate-300">2026-05-10</span></span>
                                        <span>Target: <span className="text-slate-300">2026-05-25</span></span>
                                    </div>
                                </div>
                            </div>
                        </div>
                    ))}
                </div>
            </div>

            <div className="grid grid-cols-1 md:grid-cols-2 gap-8">
                <div className="bg-slate-900/40 border border-white/5 rounded-3xl p-8">
                    <h4 className="text-[10px] font-black uppercase tracking-widest text-slate-500 mb-6">Execution Velocity</h4>
                    <div className="flex items-end gap-2 h-32">
                        {[40, 65, 45, 80, 55, 90, 75].map((h, i) => (
                            <div key={i} className="flex-1 bg-blue-500/20 hover:bg-blue-500/40 transition-all rounded-t-sm relative group" style={{ height: `${h}%` }}>
                                <div className="absolute -top-6 left-1/2 -translate-x-1/2 text-[8px] text-white opacity-0 group-hover:opacity-100 transition-opacity font-mono">{h}%</div>
                            </div>
                        ))}
                    </div>
                    <div className="flex justify-between mt-4 text-[8px] font-black text-slate-600 uppercase tracking-widest">
                        <span>Mon</span>
                        <span>Tue</span>
                        <span>Wed</span>
                        <span>Thu</span>
                        <span>Fri</span>
                        <span>Sat</span>
                        <span>Sun</span>
                    </div>
                </div>

                <div className="bg-slate-900/40 border border-white/5 rounded-3xl p-8 flex flex-col justify-center">
                    <div className="text-center">
                        <p className="text-[10px] font-black uppercase tracking-widest text-slate-500 mb-2">Project Completion</p>
                        <p className="text-5xl font-black text-white tracking-tighter mb-4">68.4%</p>
                        <div className="flex justify-center gap-4 text-[10px] font-black uppercase tracking-widest">
                            <span className="text-emerald-400">+2.3% ahead</span>
                            <span className="text-slate-600">vs plan</span>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    );
};

export default LiveMilestoneMonitoringUI;
