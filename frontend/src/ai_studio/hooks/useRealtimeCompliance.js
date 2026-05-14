import { useState, useEffect } from 'react';
import { aiStudioApi } from '../services/aiStudioApi';
import { AIStudioWebSocket } from '../services/websocketClient';

export const useRealtimeCompliance = (sessionId) => {
  const [violations, setViolations] = useState([]);
  const [loading, setLoading] = useState(false);

  const fetchCompliance = async () => {
    if (!sessionId) return;
    setLoading(true);
    try {
      // In a real scenario, we might pass the latest geometry here 
      // but for now, the backend maintains the state via sync.
      const result = await aiStudioApi.getRealtimeCompliance(sessionId, {});
      if (result.success) {
        setViolations(result.data.active_violations || []);
      }
    } catch (err) {
      console.error('Compliance fetch error:', err);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    if (!sessionId) return;

    fetchCompliance();

    const ws = new AIStudioWebSocket(sessionId);
    ws.connect();

    const unsubscribe = ws.subscribe((message) => {
      // If any geometry event happens, re-validate compliance
      if (message.type === 'EVENT' && ['WALL_MOVE', 'ROOM_EDIT', 'OPENING_UPDATE'].includes(message.event_type)) {
        fetchCompliance();
      }
    });

    return () => {
      unsubscribe();
      ws.disconnect();
    };
  }, [sessionId]);

  return { violations, loading, refresh: fetchCompliance };
};
