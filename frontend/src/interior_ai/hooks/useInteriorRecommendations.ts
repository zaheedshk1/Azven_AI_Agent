import { useState, useEffect } from 'react';
import { interiorAiApi } from '../services/interior_ai_api';

export const useInteriorRecommendations = (roomState: any, budgetTier: string) => {
    const [recommendations, setRecommendations] = useState([]);
    const [loading, setLoading] = useState(false);
    const [error, setError] = useState<string | null>(null);

    const fetchRecommendations = async () => {
        if (!roomState) return;
        setLoading(true);
        try {
            const data = await interiorAiApi.getRecommendations(roomState, budgetTier);
            setRecommendations(data.recommendations);
        } catch (err: any) {
            setError(err.message);
        } finally {
            setLoading(false);
        }
    };

    useEffect(() => {
        fetchRecommendations();
    }, [roomState, budgetTier]);

    return { recommendations, loading, error, refetch: fetchRecommendations };
};
