import React from 'react';

const ExecutionDependencyGraph = ({ dependencies }) => {
    const mockDeps = [
        { task: 'Waterproofing', dependants: ['Tiling', 'Sanitary Fixtures'] },
        { task: 'Electrical Conduit', dependants: ['Wiring', 'False Ceiling'] },
        { task: 'Flooring', dependants: ['Furniture', 'Painting Base'] },
    ];

    const data = dependencies || mockDeps;

    return (
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            {data.map((dep, idx) => (
                <div key={idx} className="bg-slate-800/20 border border-slate-700/30 p-4 rounded-xl">
                    <div className="flex items-center gap-3 mb-4">
                        <div className="w-2 h-2 bg-blue-500 rounded-full shadow-[0_0_10px_#3b82f6]"></div>
                        <span className="text-sm font-black text-slate-100 uppercase tracking-widest">{dep.task}</span>
                    </div>
                    <div className="flex flex-wrap gap-2 ml-5 relative">
                        <div className="absolute -left-3 top-0 bottom-0 w-px bg-slate-700"></div>
                        {dep.dependants.map((child, cIdx) => (
                            <div key={cIdx} className="bg-slate-900 border border-slate-700 px-3 py-1.5 rounded-lg flex items-center gap-2 transition-transform hover:scale-105">
                                <span className="text-blue-400 text-xs">↳</span>
                                <span className="text-[11px] font-bold text-slate-300">{child}</span>
                            </div>
                        ))}
                    </div>
                </div>
            ))}
        </div>
    );
};

export default ExecutionDependencyGraph;
