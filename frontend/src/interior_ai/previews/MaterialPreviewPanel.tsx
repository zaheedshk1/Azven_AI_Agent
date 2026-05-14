import React from 'react';

export const MaterialPreviewPanel = ({ materials }: any) => {
    return (
        <div className="p-4 bg-white rounded-xl border border-gray-100 mt-4">
            <h3 className="text-sm font-bold text-gray-700 mb-4 uppercase tracking-widest">Symbolic Material Library</h3>
            <div className="space-y-3">
                {materials.map((mat: any, idx: number) => (
                    <div key={idx} className="flex items-center gap-3 p-2 rounded bg-gray-50 border border-gray-100">
                        <div className="w-10 h-10 rounded shadow-inner" style={{ 
                            background: mat.texture_pattern || mat.base_color,
                            backgroundSize: 'cover'
                        }}></div>
                        <div className="flex-1">
                            <div className="text-xs font-bold">{mat.name}</div>
                            <div className="text-[10px] text-gray-500 uppercase">{mat.tier} • {mat.category}</div>
                        </div>
                        <div className={`text-[10px] px-2 py-0.5 rounded-full font-bold ${
                            mat.harmony === 'EXCELLENT' ? 'bg-green-100 text-green-700' : 'bg-blue-100 text-blue-700'
                        }`}>
                            {mat.harmony}
                        </div>
                    </div>
                ))}
            </div>
        </div>
    );
};
