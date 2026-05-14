import { useState, useEffect } from 'react';
import { aiStudioApi } from '../services/aiStudioApi';
import { AIStudioWebSocket } from '../services/websocketClient';

export const useRiskScores = (sessionId) => {
  const [riskData, setRiskData] = useState(null);
  const [loading, setLoading] = useState(false);

  const fetchRiskScore = async () => {
    if (!sessionId) return;
    setLoading(true);
    try {
      const result = await aiStudioApi.getRiskScore(sessionId);
      if (result.success) {
        // Handle both formats (result.data or result.risk_score)
        setRiskData(result.risk_score !== undefined ? { overall_score: result.risk_score * 100 } : result.data);
      }
    } catch (err) {
      console.error('Risk score fetch error:', err);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    if (!sessionId) return;

    fetchRiskScore();

    const ws = new AIStudioWebSocket(sessionId);
    ws.connect();

    const unsubscribe = ws.subscribe((message) => {
      if (message.type === 'EVENT' && ['WALL_MOVE', 'ROOM_EDIT', 'OPENING_UPDATE'].includes(message.event_type)) {
        fetchRiskScore();
      }
    });

    return () => {
      unsubscribe();
      ws.disconnect();
    };
  }, [sessionId]);

  return { riskData, loading, refresh: fetchRiskScore };
};
