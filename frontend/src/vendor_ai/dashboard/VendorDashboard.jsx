import React, { useState, useEffect } from 'react';
import './VendorDashboard.css';

const VendorDashboard = ({ session_id, context }) => {
    const [data, setData] = useState(null);
    const [loading, setLoading] = useState(true);

    useEffect(() => {
        fetch('/api/vendor/studio/dashboard', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ session_id, context })
        })
        .then(res => res.json())
        .then(resData => {
            setData(resData);
            setLoading(false);
        });
    }, [session_id]);

    if (loading) return <div>Loading Vendor Dashboard...</div>;

    return (
        <div className="vendor-dashboard">
            <h3>Vendor Coordination Dashboard</h3>
            <div className="stats-grid">
                <div className="stat-card">
                    <label>Active Vendors</label>
                    <span>{data?.coordination?.involved_partners?.length || 0}</span>
                </div>
                <div className="stat-card">
                    <label>Procurement Health</label>
                    <span className="health-good">EXCELLENT</span>
                </div>
            </div>
            {/* Detailed sections for inventory, pricing, etc. */}
        </div>
    );
};

export default VendorDashboard;
