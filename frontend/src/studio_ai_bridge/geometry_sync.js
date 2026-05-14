/**
 * Dedicated bridge for high-frequency geometry synchronization.
 */
export class GeometrySyncBridge {
    constructor(bridge) {
        this.bridge = bridge;
        this.lastSync = 0;
        this.syncThrottleMs = 500; // Throttle high-frequency updates
    }

    async throttledSync(geometry) {
        const now = Date.now();
        if (now - this.lastSync > this.syncThrottleMs) {
            this.lastSync = now;
            return await this.bridge.syncFullState(geometry);
        }
    }
}
