/**
 * API Service for Interactive AI Design Studio
 */

const API_BASE_URL = 'http://localhost:8000';

export const aiStudioApi = {
  // Session Management
  startSession: async (projectId, userId) => {
    const response = await fetch(`${API_BASE_URL}/studio/session/start`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ project_id: projectId, user_id: userId })
    });
    return response.json();
  },

  getSession: async (sessionId) => {
    const response = await fetch(`${API_BASE_URL}/studio/session/${sessionId}`);
    return response.json();
  },

  // Geometry Sync
  syncUpdate: async (sessionId, updateData) => {
    const response = await fetch(`${API_BASE_URL}/studio/sync/update`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ session_id: sessionId, ...updateData })
    });
    return response.json();
  },

  // Compliance
  getRealtimeCompliance: async (sessionId, geometry) => {
    const response = await fetch(`${API_BASE_URL}/realtime-compliance/validate`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ session_id: sessionId, geometry })
    });
    return response.json();
  },

  getRiskScore: async (sessionId) => {
    const response = await fetch(`${API_BASE_URL}/realtime-compliance/risk/${sessionId}`);
    return response.json();
  },

  // Recommendations
  getRecommendations: async (sessionId, geometry) => {
    const response = await fetch(`${API_BASE_URL}/recommendations/analyze`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ session_id: sessionId, geometry })
    });
    return response.json();
  },

  // Traces
  getTraces: async (sessionId) => {
    const response = await fetch(`${API_BASE_URL}/studio/trace`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ session_id: sessionId })
    });
    return response.json();
  }
};
