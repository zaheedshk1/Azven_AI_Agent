const BASE_URL = 'http://localhost:8000/builder';

export const builderStudioService = {
    getDashboardLive: async (session_id) => {
        const res = await fetch(`${BASE_URL}/dashboard/live?session_id=${session_id}`);
        return await res.json();
    },
    getProgressZones: async (session_id) => {
        const res = await fetch(`${BASE_URL}/progress/zones?session_id=${session_id}`);
        return await res.json();
    },
    getWorkflowTimeline: async (session_id) => {
        const res = await fetch(`${BASE_URL}/workflow/timeline?session_id=${session_id}`);
        return await res.json();
    },
    getContractorsStatus: async (session_id) => {
        const res = await fetch(`${BASE_URL}/contractors/status?session_id=${session_id}`);
        return await res.json();
    },
    getRecommendationsLive: async (session_id) => {
        const res = await fetch(`${BASE_URL}/recommendations/live?session_id=${session_id}`);
        return await res.json();
    },
    getAlertsLive: async (session_id) => {
        const res = await fetch(`${BASE_URL}/alerts/live?session_id=${session_id}`);
        return await res.json();
    },
    // Multi-Agent Coordination Endpoints
    getMultiAgentDashboard: async (session_id) => {
        const res = await fetch(`${BASE_URL}/multi-agent/live?session_id=${session_id}`);
        return await res.json();
    },
    syncMultiAgentState: async (message) => {
        const res = await fetch(`${BASE_URL}/multi-agent/sync`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(message)
        });
        return await res.json();
    },
    getMultiAgentTraces: async (session_id) => {
        const res = await fetch(`${BASE_URL}/multi-agent/traces?session_id=${session_id}`);
        return await res.json();
    }
};
