import React from 'react';

const ThemeCard = ({ theme, isActive, onClick }: any) => (
    <div 
        className={`p-3 rounded-lg border-2 cursor-pointer transition-all ${
            isActive ? 'border-indigo-600 bg-indigo-50 shadow-md' : 'border-gray-100 hover:border-gray-300 bg-white'
        }`}
        onClick={onClick}
    >
        <div className="font-bold text-sm mb-1">{theme.name}</div>
        <div className="flex gap-1 mb-2">
            {theme.palette.map((color: string, i: number) => (
                <div key={i} className="w-4 h-4 rounded-full border border-gray-200" style={{ backgroundColor: color }}></div>
            ))}
        </div>
        <div className="text-[10px] text-gray-500 uppercase tracking-tighter">{theme.style}</div>
    </div>
);

export const ThemePreviewPanel = ({ themes, activeThemeId, onThemeSelect }: any) => {
    return (
        <div className="p-4 bg-white rounded-xl border border-gray-100">
            <h3 className="text-sm font-bold text-gray-700 mb-4 uppercase tracking-widest">Active Theme Previews</h3>
            <div className="grid grid-cols-2 gap-3">
                {themes.map((theme: any) => (
                    <ThemeCard 
                        key={theme.id}
                        theme={theme}
                        isActive={theme.id === activeThemeId}
                        onClick={() => onThemeSelect(theme.id)}
                    />
                ))}
            </div>
        </div>
    );
};
