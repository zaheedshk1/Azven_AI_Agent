import React from 'react';

const ConstructionWorkflowTimeline = ({ timeline }) => {
    const mockTimeline = [
        { id: 1, task: 'Site Prep', start: 'Week 1', duration: '2 weeks', status: 'COMPLETED' },
        { id: 2, task: 'Structural', start: 'Week 3', duration: '4 weeks', status: 'IN_PROGRESS' },
        { id: 3, task: 'MEP Rough-in', start: 'Week 5', duration: '3 weeks', status: 'PENDING' },
        { id: 4, task: 'Flooring', start: 'Week 8', duration: '2 weeks', status: 'PENDING' },
    ];

    const data = timeline || mockTimeline;

    return (
        <div className="relative mt-4">
            <div className="absolute left-4 top-0 bottom-0 w-0.5 bg-slate-800"></div>
            <div className="space-y-8 relative">
                {data.map((item, idx) => (
                    <div key={item.id} className="flex items-start ml-1 group">
                        <div className={`w-8 h-8 rounded-full border-4 border-slate-950 z-10 flex items-center justify-center transition-all group-hover:scale-125 ${
                            item.status === 'COMPLETED' ? 'bg-emerald-500' : 
                            item.status === 'IN_PROGRESS' ? 'bg-blue-500 animate-pulse' : 
                            'bg-slate-700'
                        }`}>
                            {item.status === 'COMPLETED' && (
                                <svg className="w-4 h-4 text-white" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={3} d="M5 13l4 4L19 7" />
                                </svg>
                            )}
                        </div>
                        <div className="ml-6">
                            <h4 className="text-sm font-black text-slate-200 uppercase tracking-wider">{item.task}</h4>
                            <div className="flex gap-4 mt-1">
                                <span className="text-[10px] font-bold text-slate-500 uppercase">{item.start}</span>
                                <span className="text-[10px] font-black text-blue-400 uppercase">{item.duration}</span>
                            </div>
                        </div>
                    </div>
                ))}
            </div>
        </div>
    );
};

export default ConstructionWorkflowTimeline;
