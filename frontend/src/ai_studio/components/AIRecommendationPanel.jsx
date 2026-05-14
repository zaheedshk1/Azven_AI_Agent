import React from 'react';
import SuggestionCard from './SuggestionCard';

const AIRecommendationPanel = ({ recommendations, loading, onAccept, onReject }) => {
  return (
    <div style={{
      width: '320px',
      backgroundColor: '#f1f3f5',
      borderLeft: '1px solid #dee2e6',
      display: 'flex',
      flexDirection: 'column',
      height: '100%'
    }}>
      <div style={{ padding: '16px', borderBottom: '1px solid #dee2e6', backgroundColor: '#fff' }}>
        <h3 style={{ margin: 0, fontSize: '16px', color: '#1a1a1a' }}>AI Recommendations</h3>
        <span style={{ fontSize: '12px', color: '#6c757d' }}>
          {loading ? 'Analyzing design...' : `${recommendations.length} suggestions found`}
        </span>
      </div>
      
      <div style={{ flex: 1, overflowY: 'auto', padding: '16px' }}>
        {recommendations.length > 0 ? (
          recommendations.map((rec, index) => (
            <SuggestionCard 
              key={index} 
              suggestion={rec} 
              onAccept={onAccept}
              onReject={onReject}
            />
          ))
        ) : (
          !loading && (
            <div style={{ textAlign: 'center', marginTop: '40px', color: '#adb5bd' }}>
              <p style={{ fontSize: '14px' }}>No recommendations yet.</p>
              <p style={{ fontSize: '12px' }}>Start designing to see AI suggestions.</p>
            </div>
          )
        )}
        {loading && (
          <div style={{ textAlign: 'center', marginTop: '20px' }}>
            <div className="spinner" style={{ margin: '0 auto' }}></div>
            <p style={{ fontSize: '12px', color: '#6c757d', marginTop: '10px' }}>Updating analysis...</p>
          </div>
        )}
      </div>
    </div>
  );
};

export default AIRecommendationPanel;
