import React from 'react';

const SiteHealthWidget = ({ health }) => {
    const status = health?.status_label || 'STABLE';
    const score = health?.overall_score || 100;

    const getStatusColor = (s) => {
        switch (s) {
            case 'CRITICAL': return 'text-red-500 bg-red-500/10 border-red-500/50';
            case 'WARNING': return 'text-orange-500 bg-orange-500/10 border-orange-500/50';
            default: return 'text-emerald-500 bg-emerald-500/10 border-emerald-500/50';
        }
    };

    return (
        <div className={`flex items-center gap-4 px-4 py-2 rounded-full border backdrop-blur-sm ${getStatusColor(status)}`}>
            <div className="flex flex-col">
                <span className="text-xs uppercase tracking-wider font-bold opacity-70">Site Health</span>
                <span className="text-sm font-black">{status}</span>
            </div>
            <div className="w-px h-8 bg-current opacity-20 mx-1"></div>
            <div className="text-2xl font-bold">{score}%</div>
        </div>
    );
};

export default SiteHealthWidget;
