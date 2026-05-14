import React from 'react';

const ContractorCoordinationConsole = ({ contractors = [] }) => {
    const mockContractors = [
        { name: 'Elite Civil Works', trade: 'CIVIL', status: 'ACTIVE', crew: 12, progress: 92, zone: 'Zone A' },
        { name: 'PowerGrid Solutions', trade: 'ELECTRICAL', status: 'ACTIVE', crew: 5, progress: 45, zone: 'Zone B' },
        { name: 'AquaFlow Plumbing', trade: 'PLUMBING', status: 'DELAYED', crew: 3, progress: 12, zone: 'Zone A' },
        { name: 'LuxDecor Painters', trade: 'PAINTING', status: 'IDLE', crew: 0, progress: 0, zone: 'Pending' },
    ];

    const displayList = contractors.length > 0 ? contractors : mockContractors;

    return (
        <div className="overflow-x-auto h-full pb-10 custom-scrollbar">
            <table className="w-full text-left border-collapse">
                <thead className="sticky top-0 bg-slate-900 z-10">
                    <tr className="border-b border-slate-800 text-[10px] uppercase tracking-widest text-slate-500 font-black">
                        <th className="py-3 px-4">Contractor</th>
                        <th className="py-3 px-4">Trade</th>
                        <th className="py-3 px-4">Active Zone</th>
                        <th className="py-3 px-4">Crew</th>
                        <th className="py-3 px-4">Progress</th>
                        <th className="py-3 px-4">Status</th>
                    </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/50">
                    {displayList.map((c, i) => (
                        <tr key={i} className="hover:bg-slate-800/20 transition-colors group">
                            <td className="py-4 px-4">
                                <div className="font-bold text-slate-200 group-hover:text-white">{c.name}</div>
                            </td>
                            <td className="py-4 px-4 text-xs font-medium text-slate-400">{c.trade}</td>
                            <td className="py-4 px-4 text-xs text-slate-300 italic">{c.zone}</td>
                            <td className="py-4 px-4 text-xs font-bold text-slate-200">{c.crew}</td>
                            <td className="py-4 px-4">
                                <div className="flex items-center gap-2">
                                    <div className="w-16 h-1 bg-slate-800 rounded-full overflow-hidden">
                                        <div className="h-full bg-blue-500" style={{ width: `${c.progress}%` }}></div>
                                    </div>
                                    <span className="text-[10px] font-black">{c.progress}%</span>
                                </div>
                            </td>
                            <td className="py-4 px-4">
                                <span className={`text-[9px] font-black px-2 py-0.5 rounded-full ${
                                    c.status === 'ACTIVE' ? 'bg-emerald-500/10 text-emerald-400 border border-emerald-500/30' :
                                    c.status === 'DELAYED' ? 'bg-red-500/10 text-red-400 border border-red-500/30' :
                                    'bg-slate-800 text-slate-400 border border-slate-700'
                                }`}>
                                    {c.status}
                                </span>
                            </td>
                        </tr>
                    ))}
                </tbody>
            </table>
        </div>
    );
};

export default ContractorCoordinationConsole;
