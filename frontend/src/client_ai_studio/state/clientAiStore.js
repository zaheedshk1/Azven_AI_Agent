// Simple observable store for Client AI state
export const clientAiStore = {
  state: {
    profile: null,
    financialData: null,
    emotionalData: null,
    recommendations: null,
    history: []
  },
  
  listeners: [],

  subscribe(listener) {
    this.listeners.push(listener);
    return () => {
      this.listeners = this.listeners.filter(l => l !== listener);
    };
  },

  updateState(delta) {
    this.state = { ...this.state, ...delta };
    this.notify();
  },

  notify() {
    this.listeners.forEach(l => l(this.state));
  },

  getProfile() { return this.state.profile; },
  getFinancial() { return this.state.financialData; },
  getRecommendations() { return this.state.recommendations; }
};
