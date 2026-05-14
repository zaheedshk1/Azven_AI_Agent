import React, { useState } from 'react';

const ExecutionTraceViewer = ({ traces }) => {
    const [expanded, setExpanded] = useState(null);

    const mockTraces = [
        { id: 'T1', action: 'RECOVERY_TRIGGERED', timestamp: '14:22:05', logic: ['Detected 3-day drift in Tiling', 'Calculated 15% handover risk', 'Initiated skilled labor scaling'] },
        { id: 'T2', action: 'SEQUENCING_OPTIMIZED', timestamp: '11:15:30', logic: ['Parallelized electrical and HVAC rough-ins', 'Validated 0 safety conflicts', 'Gained 2 days in schedule'] },
    ];

    const data = traces || mockTraces;

    return (
        <div className="space-y-3">
            {data.map((trace) => (
                <div key={trace.id} className="bg-slate-900 border border-slate-800 rounded-lg overflow-hidden transition-all hover:border-slate-700">
                    <button 
                        onClick={() => setExpanded(expanded === trace.id ? null : trace.id)}
                        className="w-full flex items-center justify-between p-3 text-left group"
                    >
                        <div className="flex items-center gap-3">
                            <span className="text-[10px] font-black text-blue-500 font-mono tracking-tighter">{trace.timestamp}</span>
                            <span className="text-xs font-black text-slate-200 uppercase tracking-widest">{trace.action}</span>
                        </div>
                        <span className={`text-slate-500 group-hover:text-slate-300 transition-transform ${expanded === trace.id ? 'rotate-180' : ''}`}>
                            ▼
                        </span>
                    </button>
                    {expanded === trace.id && (
                        <div className="px-4 pb-4 pt-1 ml-10 relative">
                            <div className="absolute left-[-15px] top-0 bottom-4 w-px bg-slate-800"></div>
                            <ul className="space-y-2">
                                {trace.logic.map((step, idx) => (
                                    <li key={idx} className="text-[11px] text-slate-400 font-medium flex gap-2">
                                        <span className="text-blue-500/50">•</span>
                                        {step}
                                    </li>
                                ))}
                            </ul>
                        </div>
                    )}
                </div>
            ))}
        </div>
    );
};

export default ExecutionTraceViewer;
