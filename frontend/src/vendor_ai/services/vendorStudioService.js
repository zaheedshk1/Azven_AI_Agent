export const fetchVendorDashboard = async (session_id, context) => {
    const res = await fetch('/api/vendor/studio/dashboard', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ session_id, context })
    });
    return res.json();
};

export const fetchInventory = async (session_id, items) => {
    const res = await fetch('/api/vendor/studio/inventory', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ session_id, items })
    });
    return res.json();
};
