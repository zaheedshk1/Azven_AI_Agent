import { useEffect, useState } from 'react';

const useVendorRealtime = (session_id) => {
    const [events, setEvents] = useState([]);
    const [lastEvent, setLastEvent] = useState(null);

    useEffect(() => {
        if (!session_id) return;

        const ws = new WebSocket(`ws://${window.location.host}/api/vendor/realtime/ws/${session_id}`);

        ws.onmessage = (event) => {
            const data = JSON.parse(event.data);
            setLastEvent(data);
            setEvents(prev => [...prev, data]);
        };

        return () => ws.close();
    }, [session_id]);

    return { events, lastEvent };
};

export default useVendorRealtime;
