import React, { useState, useEffect } from 'react';

const CoordinationTimeline = ({ sessionId }) => {
  const [events, setEvents] = useState([]);

  useEffect(() => {
    // In a real implementation, this would subscribe to a websocket or poll /interior/multi-agent/session/{sessionId}
    const mockEvents = [
      { id: 1, time: '12:00:01', agent: 'System', activity: 'Multi-agent coordination cycle initiated', type: 'COORDINATION_START', status: 'COMPLETE' },
      { id: 2, time: '12:00:02', agent: 'GeometryAI', activity: 'Executing GeometryAI domain analysis', type: 'AGENT_EXECUTION', status: 'COMPLETE' },
      { id: 3, time: '12:00:03', agent: 'ComplianceAI', activity: 'Executing ComplianceAI domain analysis', type: 'AGENT_EXECUTION', status: 'COMPLETE' },
      { id: 4, time: '12:00:04', agent: 'InteriorAI', activity: 'Executing InteriorAI domain analysis', type: 'AGENT_EXECUTION', status: 'COMPLETE' },
      { id: 5, time: '12:00:05', agent: 'System', activity: 'Detecting cross-agent design conflicts', type: 'CONFLICT_ANALYSIS', status: 'COMPLETE' },
      { id: 6, time: '12:00:06', agent: 'System', activity: 'Synthesizing design consensus', type: 'CONSENSUS_BUILDING', status: 'COMPLETE' },
      { id: 7, time: '12:00:07', agent: 'System', activity: 'Merging multi-agent recommendations', type: 'RECOMMENDATION_SYNTHESIS', status: 'COMPLETE' },
      { id: 8, time: '12:00:08', agent: 'System', activity: 'Multi-agent coordination cycle finalized', type: 'COORDINATION_COMPLETE', status: 'COMPLETE' },
    ];
    setEvents(mockEvents);
  }, [sessionId]);

  const getStatusColor = (status) => {
    switch (status) {
      case 'COMPLETE': return 'bg-green-500';
      case 'PROCESSING': return 'bg-blue-500 animate-pulse';
      case 'FAILED': return 'bg-red-500';
      default: return 'bg-gray-500';
    }
  };

  const getIcon = (type) => {
    if (type.includes('AGENT')) return '🤖';
    if (type.includes('CONFLICT')) return '⚠️';
    if (type.includes('CONSENSUS')) return '🤝';
    if (type.includes('RECOMMENDATION')) return '💡';
    return '⚙️';
  };

  return (
    <div className="bg-gray-800 p-4 rounded border border-gray-700 h-full flex flex-col">
      <h3 className="text-lg font-semibold mb-4 flex items-center">
        <span className="mr-2">🕒</span> Coordination Timeline
      </h3>
      <div className="space-y-4 overflow-y-auto pr-2 flex-grow custom-scrollbar">
        {events.map((event, index) => (
          <div key={event.id} className="relative pl-8 pb-4 last:pb-0">
            {/* Timeline Line */}
            {index !== events.length - 1 && (
              <div className="absolute left-[7px] top-4 bottom-0 w-[2px] bg-gray-600" />
            )}
            
            {/* Timeline Dot */}
            <div className={`absolute left-0 top-1 w-4 h-4 rounded-full border-2 border-gray-900 z-10 ${getStatusColor(event.status)}`} />
            
            <div className="flex justify-between items-start mb-1">
              <span className="text-[10px] font-mono text-gray-500 uppercase">{event.time}</span>
              <span className="text-[10px] px-1 bg-gray-700 rounded text-gray-400">{event.type}</span>
            </div>
            
            <div className="bg-gray-750 p-2 rounded border border-gray-700 hover:border-blue-500 transition-colors cursor-default">
              <div className="flex items-center mb-1">
                <span className="mr-2 text-sm">{getIcon(event.type)}</span>
                <span className="text-sm font-bold text-blue-300">{event.agent}</span>
              </div>
              <p className="text-xs text-gray-300 leading-relaxed">
                {event.activity}
              </p>
            </div>
          </div>
        ))}
      </div>
      
      {events.length === 0 && (
        <div className="flex-grow flex items-center justify-center text-gray-500 text-sm italic">
          No coordination events recorded yet.
        </div>
      )}
    </div>
  );
};

export default CoordinationTimeline;
