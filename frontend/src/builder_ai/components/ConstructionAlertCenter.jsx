import React from 'react';

const ConstructionAlertCenter = ({ alerts = [] }) => {
    return (
        <div className="space-y-2 max-h-[300px] overflow-y-auto pr-2 custom-scrollbar">
            {alerts.length === 0 && (
                <div className="text-slate-600 text-[11px] uppercase font-bold text-center py-4 tracking-widest opacity-50">
                    No active alerts
                </div>
            )}
            {alerts.map((alert, idx) => (
                <div key={alert.id || idx} className={`p-3 rounded-lg border flex flex-col gap-1 ${
                    alert.severity === 'CRITICAL' ? 'bg-red-500/10 border-red-500/30' :
                    alert.severity === 'HIGH' ? 'bg-orange-500/10 border-orange-500/30' :
                    'bg-slate-800 border-slate-700'
                }`}>
                    <div className="flex justify-between items-center">
                        <span className={`text-[9px] font-black uppercase ${
                            alert.severity === 'CRITICAL' ? 'text-red-400' :
                            alert.severity === 'HIGH' ? 'text-orange-400' :
                            'text-slate-400'
                        }`}>{alert.severity || 'INFO'}</span>
                        <button className="text-[10px] text-slate-500 hover:text-slate-300">Acknowledge</button>
                    </div>
                    <p className="text-xs font-bold text-slate-200">{alert.message}</p>
                    <div className="text-[9px] opacity-40 italic">{new Date().toLocaleTimeString()}</div>
                </div>
            ))}
        </div>
    );
};

export default ConstructionAlertCenter;
