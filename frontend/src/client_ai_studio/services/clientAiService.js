const BASE_URL = 'http://localhost:8000';

export const clientAiService = {
  // Questionnaire
  getQuestionnaire: async (sessionId) => {
    const res = await fetch(`${BASE_URL}/client/questionnaire/start`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ session_id: sessionId })
    });
    return res.json();
  },

  submitAnswer: async (sessionId, questionId, answer) => {
    const res = await fetch(`${BASE_URL}/client/questionnaire/answer`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ session_id: sessionId, question_id: questionId, answer })
    });
    return res.json();
  },

  // Emotional Analysis
  analyzeEmotional: async (clientData, spatialData) => {
    const res = await fetch(`${BASE_URL}/client/emotional/analyze`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ client_data: clientData, spatial_data: spatialData })
    });
    return res.json();
  },

  // Financial Analysis
  analyzeFinancial: async (clientData) => {
    const res = await fetch(`${BASE_URL}/client/financial/analyze`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(clientData)
    });
    return res.json();
  },

  // Recommendations
  generateRecommendations: async (clientData, spatialData) => {
    const res = await fetch(`${BASE_URL}/client/recommendation/generate`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ client_data: clientData, spatial_data: spatialData })
    });
    return res.json();
  },

  // Multi-Agent Coordination
  updateCoordination: async (sessionId, questionnaireAnswers) => {
    const res = await fetch(`${BASE_URL}/client/coordination/update/${sessionId}`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(questionnaireAnswers)
    });
    return res.json();
  },

  getCoordinationState: async (sessionId) => {
    const res = await fetch(`${BASE_URL}/client/coordination/state/${sessionId}`);
    return res.json();
  }
};
