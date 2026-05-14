import { clientAiService } from '../services/clientAiService';

export class ClientAIWorkflowManager {
  constructor(sessionId, onStateUpdate) {
    this.sessionId = sessionId;
    this.onStateUpdate = onStateUpdate;
    this.currentStep = 'QUESTIONNAIRE';
    this.profile = null;
    this.financialData = null;
    this.emotionalData = null;
    this.recommendations = null;
  }

  async start() {
    this.updateState({ loading: true });
    try {
      const initial = await clientAiService.getQuestionnaire(this.sessionId);
      this.updateState({ 
        loading: false, 
        currentQuestion: initial.next_question,
        progress: 0
      });
    } catch (err) {
      this.updateState({ loading: false, error: err.message });
    }
  }

  async processAnswer(questionId, answer) {
    this.updateState({ loading: true });
    try {
      const result = await clientAiService.submitAnswer(this.sessionId, questionId, answer);
      
      // Multi-agent coordination update (triggered on key milestones or every few answers)
      if (result.progress > 0.2 || result.is_complete) {
          this.runCoordinationUpdate();
      }

      if (result.is_complete) {
        this.profile = result.final_profile || result.current_profile;
        await this.runDownstreamAnalysis();
      } else {
        this.updateState({
          loading: false,
          currentQuestion: result.next_question,
          progress: result.progress,
          profile: result.current_profile
        });
      }
    } catch (err) {
      this.updateState({ loading: false, error: err.message });
    }
  }

  async runDownstreamAnalysis() {
    this.updateState({ loading: true, status: 'Analyzing lifestyle & finances...' });
    try {
      // Parallel execution of independent analyses
      const [fin, emotional, recs] = await Promise.all([
        clientAiService.analyzeFinancial(this.profile),
        clientAiService.analyzeEmotional(this.profile, { rooms: [], corridors: [] }),
        clientAiService.generateRecommendations(this.profile, { rooms: [], corridors: [] })
      ]);

      this.financialData = fin;
      this.emotionalData = emotional;
      this.recommendations = recs;

      this.updateState({
        loading: false,
        status: 'Analysis Complete',
        profile: this.profile,
        financialData: this.financialData,
        emotionalData: this.emotionalData,
        recommendationBundle: this.recommendations,
        isComplete: true
      });
    } catch (err) {
      this.updateState({ loading: false, error: `Analysis failed: ${err.message}` });
    }
  }

  async runCoordinationUpdate() {
    try {
      // Fetch latest summary/answers to send for coordination
      const summary = await clientAiService.getQuestionnaire(this.sessionId);
      const coordination = await clientAiService.updateCoordination(this.sessionId, summary.answers);
      
      this.updateState({
        coordinationState: {
          intent: coordination.intent,
          conflicts: coordination.conflicts,
          traces: coordination.traces
        }
      });
    } catch (err) {
      console.warn('Coordination update failed:', err.message);
    }
  }

  updateState(delta) {
    if (this.onStateUpdate) {
      this.onStateUpdate(delta);
    }
  }
}
