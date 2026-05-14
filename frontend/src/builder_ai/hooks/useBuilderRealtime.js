import { useState, useEffect } from 'react';

export const useBuilderRealtime = (session_id) => {
    const [events, setEvents] = useState([]);
    const [lastEvent, setLastEvent] = useState(null);

    useEffect(() => {
        if (!session_id) return;

        const ws = new WebSocket(`ws://localhost:8000/builder/live/ws/${session_id}`);

        ws.onmessage = (event) => {
            const data = JSON.parse(event.data);
            setLastEvent(data);
            setEvents((prev) => [data, ...prev].slice(0, 50));
        };

        ws.onclose = () => console.log("Builder WS Closed");
        ws.onerror = (err) => console.error("Builder WS Error", err);

        return () => ws.close();
    }, [session_id]);

    return { events, lastEvent };
};
