export class InteriorAiSocket {
    private socket: WebSocket | null = null;
    private sessionId: string;
    private onMessageCallback: (data: any) => void;

    constructor(sessionId: string, onMessage: (data: any) => void) {
        this.sessionId = sessionId;
        this.onMessageCallback = onMessage;
    }

    connect() {
        this.socket = new WebSocket(`ws://localhost:8000/interior/studio/ws/${this.sessionId}`);

        this.socket.onopen = () => {
            console.log(`Connected to Interior AI Studio Session: ${this.sessionId}`);
        };

        this.socket.onmessage = (event) => {
            const data = JSON.parse(event.data);
            this.onMessageCallback(data);
        };

        this.socket.onclose = () => {
            console.log("Interior AI Studio Session Closed");
        };

        this.socket.onerror = (error) => {
            console.error("WebSocket Error:", error);
        };
    }

    disconnect() {
        if (this.socket) {
            this.socket.close();
        }
    }
}
