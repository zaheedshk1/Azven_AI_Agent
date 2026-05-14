import React from 'react';

const RecoveryPlanningPanel = ({ recoveryPlans }) => {
    const mockPlans = [
        { 
            id: 'REC-001', 
            target: 'Structural Completion', 
            confidence: 85,
            actions: [
                { type: 'ADD_MANPOWER', desc: 'Increase Civil team by 5 members' },
                { type: 'PARALLEL_EXECUTION', desc: 'Start plumbing rough-in for Zone B' }
            ]
        },
        { 
            id: 'REC-002', 
            target: 'Handover Date', 
            confidence: 60,
            actions: [
                { type: 'OVERTIME_ALLOCATION', desc: 'Double shifts for painting team' }
            ]
        }
    ];

    const data = recoveryPlans || mockPlans;

    return (
        <div className="space-y-4">
            {data.map((plan) => (
                <div key={plan.id} className="bg-orange-500/5 border border-orange-500/20 rounded-xl overflow-hidden shadow-lg">
                    <div className="bg-orange-500/10 px-4 py-3 border-b border-orange-500/20 flex justify-between items-center">
                        <span className="text-[10px] font-black uppercase text-orange-400 tracking-tighter">Recovery Plan: {plan.id}</span>
                        <div className="flex items-center gap-2">
                            <span className="text-[10px] text-orange-500/70 font-bold">Confidence</span>
                            <span className="text-sm font-black text-orange-400">{plan.confidence}%</span>
                        </div>
                    </div>
                    <div className="p-4 space-y-4">
                        <h4 className="text-sm font-bold text-slate-100">Target: {plan.target}</h4>
                        <div className="space-y-2">
                            {plan.actions.map((action, idx) => (
                                <div key={idx} className="flex items-start gap-3 bg-slate-900/50 p-3 rounded-lg border border-slate-800">
                                    <div className="w-1.5 h-1.5 bg-orange-500 rounded-full mt-1.5 shadow-[0_0_8px_#f97316]"></div>
                                    <div className="flex flex-col">
                                        <span className="text-[9px] font-black text-slate-500 uppercase tracking-widest">{action.type}</span>
                                        <span className="text-xs text-slate-300 font-medium">{action.desc}</span>
                                    </div>
                                </div>
                            ))}
                        </div>
                        <button className="w-full py-2.5 bg-orange-600 hover:bg-orange-500 text-white text-[11px] font-black uppercase tracking-widest rounded-lg transition-all shadow-[0_0_15px_rgba(234,88,12,0.3)]">
                            Execute Recovery Strategy
                        </button>
                    </div>
                </div>
            ))}
        </div>
    );
};

export default RecoveryPlanningPanel;
