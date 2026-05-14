import React from 'react';

const LiveExecutionFeed = ({ events = [] }) => {
    return (
        <div className="flex-1 overflow-y-auto pr-2 space-y-3 custom-scrollbar">
            {events.length === 0 && (
                <div className="text-slate-500 text-sm text-center py-10 italic">
                    Waiting for live site events...
                </div>
            )}
            {events.map((event, idx) => (
                <div key={event.id || idx} className="bg-slate-800/30 border border-slate-700/50 p-3 rounded-lg text-sm transition-all hover:bg-slate-800/50">
                    <div className="flex justify-between items-start mb-1">
                        <span className="text-[10px] font-bold uppercase tracking-widest text-slate-500">
                            {event.type?.replace(/_/g, ' ') || 'EVENT'}
                        </span>
                        <span className="text-[10px] opacity-40">
                            {new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit', second: '2-digit' })}
                        </span>
                    </div>
                    <p className="text-slate-200 leading-tight">
                        {event.details?.message || `Site activity detected: ${event.type}`}
                    </p>
                    {event.details?.reason && (
                        <div className="mt-2 text-[11px] text-orange-400 bg-orange-400/10 px-2 py-1 rounded border border-orange-400/20">
                            Reason: {event.details.reason}
                        </div>
                    )}
                </div>
            ))}
        </div>
    );
};

export default LiveExecutionFeed;
