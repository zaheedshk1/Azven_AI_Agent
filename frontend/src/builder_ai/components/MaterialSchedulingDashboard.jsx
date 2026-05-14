import React from 'react';

const MaterialSchedulingDashboard = ({ materials }) => {
    const mockMaterials = [
        { id: 'M1', name: 'Imported Marble', arrival: 'Tomorrow', status: 'ON_TRACK', zone: 'Ground Floor Staging' },
        { id: 'M2', name: 'Ceiling Boards', arrival: 'In 3 days', status: 'DELAYED', zone: 'Terrace' },
        { id: 'M3', name: 'Oak Veneer', arrival: 'May 20', status: 'PENDING', zone: 'N/A' },
    ];

    const data = materials || mockMaterials;

    return (
        <div className="space-y-3">
            {data.map((m) => (
                <div key={m.id} className="bg-slate-900 border border-slate-800 p-4 rounded-xl flex justify-between items-center group hover:border-slate-600 transition-all">
                    <div className="flex flex-col gap-1">
                        <span className="text-[10px] font-black text-slate-500 uppercase tracking-widest">{m.id}</span>
                        <span className="text-sm font-bold text-slate-100">{m.name}</span>
                        <span className="text-[10px] text-slate-400 italic">Target: {m.zone}</span>
                    </div>
                    <div className="flex flex-col items-end gap-1">
                        <span className={`text-[9px] font-black px-2 py-0.5 rounded-full ${
                            m.status === 'ON_TRACK' ? 'bg-emerald-500/10 text-emerald-400' : 
                            m.status === 'DELAYED' ? 'bg-red-500/10 text-red-400' : 
                            'bg-slate-800 text-slate-400'
                        }`}>{m.status}</span>
                        <span className="text-xs font-black text-blue-400 font-mono uppercase">{m.arrival}</span>
                    </div>
                </div>
            ))}
        </div>
    );
};

export default MaterialSchedulingDashboard;
