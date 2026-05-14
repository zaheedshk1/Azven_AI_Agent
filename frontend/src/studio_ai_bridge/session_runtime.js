/**
 * Manages the live studio session state and heartbeat.
 */
export class SessionRuntime {
    constructor(bridge) {
        this.bridge = bridge;
        this.heartbeatInterval = null;
    }

    startHeartbeat(intervalMs = 30000) {
        if (this.heartbeatInterval) clearInterval(this.heartbeatInterval);
        
        this.heartbeatInterval = setInterval(async () => {
            try {
                await this.bridge.sendEvent('HEARTBEAT', { timestamp: Date.now() });
            } catch (error) {
                console.error('Session heartbeat failed', error);
            }
        }, intervalMs);
    }

    stopHeartbeat() {
        if (this.heartbeatInterval) {
            clearInterval(this.heartbeatInterval);
            this.heartbeatInterval = null;
        }
    }
}
