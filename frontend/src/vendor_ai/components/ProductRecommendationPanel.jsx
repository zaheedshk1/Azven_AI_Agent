import React from 'react';

const ProductRecommendationPanel = ({ recommendations }) => {
    return (
        <div className="recommendation-panel">
            <h4>AI Procurement Recommendations</h4>
            <div className="recommendation-list">
                {recommendations.map((rec, index) => (
                    <div key={index} className="recommendation-card">
                        <h5>{rec.name}</h5>
                        <p>{rec.reason}</p>
                        <div className="metrics">
                            <span>Compatibility: {rec.compatibility_score}%</span>
                            <span>Lead Time: {rec.lead_time} days</span>
                        </div>
                        <button>Select Product</button>
                    </div>
                ))}
            </div>
        </div>
    );
};

export default ProductRecommendationPanel;
