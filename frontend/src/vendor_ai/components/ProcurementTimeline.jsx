import React from 'react';

const ProcurementTimeline = ({ stages }) => {
    return (
        <div className="procurement-timeline">
            <h4>Procurement Workflow</h4>
            <div className="timeline-steps">
                {stages.map((stage, index) => (
                    <div key={index} className={`step ${stage.completed ? 'completed' : 'pending'}`}>
                        <div className="dot"></div>
                        <div className="label">{stage.name}</div>
                    </div>
                ))}
            </div>
        </div>
    );
};

export default ProcurementTimeline;
