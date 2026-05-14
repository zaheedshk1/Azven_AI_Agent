/**
 * WebSocket Client for Live AI updates
 */

export class AIStudioWebSocket {
  constructor(sessionId) {
    this.sessionId = sessionId;
    this.ws = null;
    this.listeners = new Set();
    this.url = `ws://localhost:8000/studio/ws/${sessionId}`;
  }

  connect() {
    this.ws = new WebSocket(this.url);

    this.ws.onopen = () => {
      console.log('AI Studio WebSocket connected');
    };

    this.ws.onmessage = (event) => {
      const data = JSON.parse(event.data);
      this.listeners.forEach(listener => listener(data));
    };

    this.ws.onclose = () => {
      console.log('AI Studio WebSocket disconnected');
      // Reconnect logic could be added here
    };

    this.ws.onerror = (error) => {
      console.error('AI Studio WebSocket error:', error);
    };
  }

  subscribe(callback) {
    this.listeners.add(callback);
    return () => this.listeners.delete(callback);
  }

  send(data) {
    if (this.ws && this.ws.readyState === WebSocket.OPEN) {
      this.ws.send(JSON.stringify(data));
    }
  }

  disconnect() {
    if (this.ws) {
      this.ws.close();
    }
  }
}
