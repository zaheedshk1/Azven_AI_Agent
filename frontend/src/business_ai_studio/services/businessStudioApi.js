/**
 * API Service for Interactive Business AI Studio
 */

const API_BASE_URL = 'http://localhost:8000';

export const businessStudioApi = {
  // Marketing
  getMarketingAnalytics: async (campaignId = 'CAMP_123') => {
    const response = await fetch(`${API_BASE_URL}/marketing/campaign/analyze?campaign_id=${campaignId}`);
    return response.json();
  },
  getCampaigns: async () => {
    // Note: No explicit list endpoint found, using generate as a mock or returning static list
    return { success: true, data: { campaigns: [
      { id: 'C1', name: 'Instagram Luxury', platform: 'INSTAGRAM', status: 'ACTIVE', reach: 45000, roi: '5.2x', engagement: '8.5%' },
      { id: 'C2', name: 'LinkedIn Builder', platform: 'LINKEDIN', status: 'ACTIVE', reach: 12000, roi: '3.8x', engagement: '4.2%' }
    ]}};
  },

  // CRM
  getCRMPipeline: async () => {
    const response = await fetch(`${API_BASE_URL}/crm/pipeline/analyze`);
    return response.json();
  },
  getLeads: async () => {
    // Note: No explicit list endpoint found, returning static list for demo
    return { success: true, data: { leads: [
      { id: 'L1', name: 'Rajesh Kumar', stage: 'qualified', project_type: 'Residential Villa', budget: '1.5Cr', score: 92, tags: ['Hot', 'Luxury'] },
      { id: 'L2', name: 'Anita Sharma', stage: 'lead', project_type: 'Luxury Apartment', budget: '80L', score: 75, tags: ['Warm'] },
      { id: 'L3', name: 'Suresh Gupta', stage: 'proposal', project_type: 'Commercial Office', budget: '2.5Cr', score: 88, tags: ['Hot'] }
    ]}};
  },

  // Proposals
  getProposals: async () => {
    // Returning static list for demo
    return { success: true, data: { proposals: [
      { client_name: 'Rajesh Kumar', project_type: 'Emerald Heights Villa', value: 15000000, status: 'APPROVED', updated_at: '2 hours ago' },
      { client_name: 'Suresh Gupta', project_type: 'The Hub Office', value: 25000000, status: 'SENT', updated_at: '1 day ago' }
    ]}};
  },
  generateProposal: async (leadId, projectType) => {
    const response = await fetch(`${API_BASE_URL}/proposal/generate`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ lead_id: leadId, project_id: 'PROJ_NEW', category: 'RESIDENTIAL', tier: 'LUXURY', boq_data: [] })
    });
    return response.json();
  },

  // Analytics
  getKPIDashboard: async () => {
    const response = await fetch(`${API_BASE_URL}/analytics/kpi/dashboard`);
    return response.json();
  },
  getRevenueForecast: async (period = '6M') => {
    const response = await fetch(`${API_BASE_URL}/analytics/revenue/forecast?period=${period}`);
    return response.json();
  },

  // Communications
  getCommunicationTimeline: async (clientId) => {
    const response = await fetch(`${API_BASE_URL}/business/communication/traces/${clientId}`);
    return response.json();
  },

  // Executive
  getExecutiveDashboard: async () => {
    const response = await fetch(`${API_BASE_URL}/business/realtime/dashboard`);
    return response.json();
  },

  // Traces
  getBusinessTraces: async (traceId) => {
    const response = await fetch(`${API_BASE_URL}/analytics/traces?metric_id=${traceId}`);
    return response.json();
  },

  // Multi-Agent Coordination
  orchestrateBusiness: async (sessionId, data) => {
    const response = await fetch(`${API_BASE_URL}/business/multi-agent/orchestrate?session_id=${sessionId}`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(data)
    });
    return response.json();
  },
  resolveConflicts: async (conflicts) => {
    const response = await fetch(`${API_BASE_URL}/business/multi-agent/conflicts/resolve`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(conflicts)
    });
    return response.json();
  },
  optimizeRevenue: async (currentState) => {
    const response = await fetch(`${API_BASE_URL}/business/multi-agent/revenue/optimize`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(currentState)
    });
    return response.json();
  },
  getFederatedTraces: async (traces) => {
    const response = await fetch(`${API_BASE_URL}/business/multi-agent/traces/federated`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(traces)
    });
    return response.json();
  },
  getExecutiveReasoning: async (decisions) => {
    const response = await fetch(`${API_BASE_URL}/business/multi-agent/executive/reasoning`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(decisions)
    });
    return response.json();
  },
  reachConsensus: async (agents, topic) => {
    const response = await fetch(`${API_BASE_URL}/business/multi-agent/consensus`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ agents, topic })
    });
    return response.json();
  }
};
