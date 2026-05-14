import React, { useState, useEffect, useRef } from 'react';

const LiveStudioConsole = ({ sessionId }) => {
  const [logs, setLogs] = useState([]);
  const consoleRef = useRef(null);

  useEffect(() => {
    if (!sessionId) return;

    const ws = new WebSocket(`ws://localhost:8000/studio/ws/${sessionId}`);
    
    ws.onmessage = (event) => {
      const data = JSON.parse(event.data);
      const timestamp = new Date().toLocaleTimeString();
      setLogs(prev => [...prev, { timestamp, ...data }].slice(-100));
    };

    return () => ws.close();
  }, [sessionId]);

  useEffect(() => {
    if (consoleRef.current) {
      consoleRef.current.scrollTop = consoleRef.current.scrollHeight;
    }
  }, [logs]);

  return (
    <div style={{
      height: '200px',
      backgroundColor: '#1e1e1e',
      color: '#d4d4d4',
      fontFamily: 'monospace',
      fontSize: '12px',
      padding: '8px',
      overflowY: 'auto',
      borderTop: '4px solid #333'
    }} ref={consoleRef}>
      <div style={{ color: '#569cd6', marginBottom: '8px', borderBottom: '1px solid #333', paddingBottom: '4px' }}>
        AI STUDIO CONSOLE [Active Session: {sessionId}]
      </div>
      {logs.map((log, i) => (
        <div key={i} style={{ marginBottom: '2px' }}>
          <span style={{ color: '#808080' }}>[{log.timestamp}]</span>{' '}
          <span style={{ color: log.type === 'EVENT' ? '#ce9178' : '#b5cea8' }}>
            {log.type}
          </span>:{' '}
          <span style={{ color: '#9cdcfe' }}>{log.event_type || 'SYSTEM'}</span>{' '}
          {JSON.stringify(log.data || log.message)}
        </div>
      ))}
      {logs.length === 0 && <div style={{ color: '#808080' }}>Waiting for events...</div>}
    </div>
  );
};

export default LiveStudioConsole;
