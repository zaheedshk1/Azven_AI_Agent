import { useState, useEffect } from 'react';
import { interiorAiApi } from '../services/interior_ai_api';

export const useInteriorScores = (roomState: any, budgetTier: string) => {
    const [scores, setScores] = useState<any>(null);
    const [loading, setLoading] = useState(false);

    useEffect(() => {
        const fetchScores = async () => {
            if (!roomState) return;
            setLoading(true);
            try {
                const data = await interiorAiApi.getRecommendations(roomState, budgetTier);
                setScores(data.current_scores);
            } catch (err) {
                console.error("Error fetching scores:", err);
            } finally {
                setLoading(false);
            }
        };

        fetchScores();
    }, [roomState, budgetTier]);

    return { scores, loading };
};
