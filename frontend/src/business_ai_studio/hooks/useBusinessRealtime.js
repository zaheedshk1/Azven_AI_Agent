import { useState, useEffect } from 'react';
import { BusinessWebSocket } from '../services/businessWebsocket';

export const useBusinessRealtime = (sessionId) => {
  const [events, setEvents] = useState([]);
  const [kpis, setKpis] = useState({});
  const [alerts, setAlerts] = useState([]);
  const [health, setHealth] = useState('STABLE');

  useEffect(() => {
    if (!sessionId) return;

    const ws = new BusinessWebSocket(sessionId);
    ws.connect();

    const unsubscribe = ws.subscribe((data) => {
      if (data.type === 'BUSINESS_REALTIME_UPDATE') {
        const { event_type, data: payload } = data;
        
        if (event_type === 'KPI_UPDATE') {
          setKpis(prev => ({ ...prev, ...payload }));
        } else if (event_type === 'EXECUTIVE_ALERT') {
          setAlerts(prev => [payload, ...prev].slice(0, 10));
        } else if (event_type === 'HEALTH_PROPAGATION') {
          setHealth(payload.overall_status || 'STABLE');
        } else if (event_type === 'ANOMALY_DETECTED') {
          setAlerts(prev => [{ ...payload, severity: 'CRITICAL' }, ...prev]);
        }
      }
      
      setEvents(prev => [data, ...prev].slice(0, 50));
    });

    return () => {
      unsubscribe();
      ws.disconnect();
    };
  }, [sessionId]);

  return { events, kpis, alerts, health };
};
