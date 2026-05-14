/**
 * Foundational bridge connecting the Design Studio with the AI ecosystem.
 */
export class StudioAIBridge {
    constructor(apiBaseUrl) {
        this.apiBaseUrl = apiBaseUrl;
        this.sessionId = null;
        this.projectContext = null;
    }

    async startSession(projectId, userId) {
        const response = await fetch(`${this.apiBaseUrl}/studio/session/start`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ project_id: projectId, user_id: userId })
        });
        const result = await response.json();
        if (result.success) {
            this.sessionId = result.data.session_id;
            return result.data;
        }
        throw new Error('Failed to start studio session');
    }

    async sendEvent(eventType, payload) {
        if (!this.sessionId) throw new Error('No active session');
        
        const response = await fetch(`${this.apiBaseUrl}/studio/event`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                session_id: this.sessionId,
                event_type: eventType,
                payload: payload
            })
        });
        return await response.json();
    }

    async syncFullState(geometry) {
        if (!this.sessionId) throw new Error('No active session');

        const response = await fetch(`${this.apiBaseUrl}/studio/sync`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                session_id: this.sessionId,
                geometry: geometry
            })
        });
        return await response.json();
    }

    async getSessionInfo() {
        if (!this.sessionId) throw new Error('No active session');
        const response = await fetch(`${this.apiBaseUrl}/studio/session/${this.sessionId}`);
        return await response.json();
    }
}
