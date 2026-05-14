import { useState, useEffect, useCallback } from 'react';
import { aiStudioApi } from '../services/aiStudioApi';
import { AIStudioWebSocket } from '../services/websocketClient';

export const useGeometrySync = (sessionId) => {
  const [state, setState] = useState(null);
  const [status, setStatus] = useState('idle');
  const [error, setError] = useState(null);

  const fetchState = useCallback(async () => {
    if (!sessionId) return;
    setStatus('syncing');
    try {
      const result = await aiStudioApi.getSession(sessionId);
      if (result.success) {
        setState(result.data.state);
        setStatus('synced');
      } else {
        setError('Failed to fetch session state');
        setStatus('error');
      }
    } catch (err) {
      setError(err.message);
      setStatus('error');
    }
  }, [sessionId]);

  const sendUpdate = async (updateData) => {
    if (!sessionId) return;
    try {
      const result = await aiStudioApi.syncUpdate(sessionId, updateData);
      if (result.success) {
        // Optimistic update or wait for broadcast? 
        // For now, let's assume the broadcast will update the state.
      }
    } catch (err) {
      setError(err.message);
    }
  };

  useEffect(() => {
    if (!sessionId) return;
    
    fetchState();

    const ws = new AIStudioWebSocket(sessionId);
    ws.connect();

    const unsubscribe = ws.subscribe((message) => {
      if (message.type === 'EVENT' && ['WALL_MOVE', 'ROOM_EDIT', 'OPENING_UPDATE', 'FULL_SYNC'].includes(message.event_type)) {
        // Trigger a re-fetch or use the data in the message if it contains the new state
        fetchState();
      }
    });

    return () => {
      unsubscribe();
      ws.disconnect();
    };
  }, [sessionId, fetchState]);

  return { state, status, error, sendUpdate, refresh: fetchState };
};
