import { useState, useEffect } from 'react';
import { aiStudioApi } from '../services/aiStudioApi';
import { AIStudioWebSocket } from '../services/websocketClient';

export const useAIRecommendations = (sessionId) => {
  const [recommendations, setRecommendations] = useState([]);
  const [loading, setLoading] = useState(false);

  const fetchRecommendations = async () => {
    if (!sessionId) return;
    setLoading(true);
    try {
      const result = await aiStudioApi.getRecommendations(sessionId, {});
      if (result.success) {
        setRecommendations(result.data.recommendations || []);
      }
    } catch (err) {
      console.error('Recommendations fetch error:', err);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    if (!sessionId) return;

    fetchRecommendations();

    const ws = new AIStudioWebSocket(sessionId);
    ws.connect();

    const unsubscribe = ws.subscribe((message) => {
      if (message.type === 'EVENT' && ['WALL_MOVE', 'ROOM_EDIT', 'OPENING_UPDATE'].includes(message.event_type)) {
        fetchRecommendations();
      }
    });

    return () => {
      unsubscribe();
      ws.disconnect();
    };
  }, [sessionId]);

  return { recommendations, loading, refresh: fetchRecommendations };
};
