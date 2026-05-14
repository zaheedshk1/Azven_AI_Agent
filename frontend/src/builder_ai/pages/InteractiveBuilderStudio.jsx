import React, { useState } from 'react';
import BuilderDashboard from '../dashboard/BuilderDashboard';

const InteractiveBuilderStudio = () => {
    const [sessionId] = useState('session_' + Math.random().toString(36).substr(2, 9));

    return (
        <div className="builder-studio-container">
            {/* We can add a sidebar here if needed for navigation between dashboard, timeline, etc. */}
            <BuilderDashboard session_id={sessionId} />
        </div>
    );
};

export default InteractiveBuilderStudio;
