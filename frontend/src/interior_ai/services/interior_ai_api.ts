import axios from 'axios';

const API_BASE_URL = 'http://localhost:8000/interior';

export const interiorAiApi = {
    // Recommendation Engine
    getRecommendations: async (roomState: any, budgetTier: string) => {
        const response = await axios.post(`${API_BASE_URL}/recommend/analyze`, roomState, {
            params: { budget_tier: budgetTier }
        });
        return response.data;
    },

    getLuxuryRecommendations: async (roomState: any, budgetTier: string) => {
        const response = await axios.post(`${API_BASE_URL}/recommend/luxury`, roomState, {
            params: { budget_tier: budgetTier }
        });
        return response.data;
    },

    getSpaceRecommendations: async (roomState: any) => {
        const response = await axios.post(`${API_BASE_URL}/recommend/space`, roomState);
        return response.data;
    },

    // Studio Session
    startSession: async (projectId: string) => {
        const response = await axios.post(`${API_BASE_URL}/studio/session/start`, null, {
            params: { project_id: projectId }
        });
        return response.data;
    },

    updateTargets: async (sessionId: string, style: string, budget: string) => {
        const response = await axios.post(`${API_BASE_URL}/studio/targets`, null, {
            params: { session_id: sessionId, style, budget }
        });
        return response.data;
    },

    // BOQ Intelligence
    getFullBoq: async (projectId: string, roomsData: any[], tier: string) => {
        const response = await axios.post(`${API_BASE_URL}/boq/generate`, {
            project_id: projectId,
            rooms_data: roomsData,
            tier: tier
        });
        return response.data;
    }
};
