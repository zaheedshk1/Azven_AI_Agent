import React, { useState } from 'react';

const DynamicQuestionnairePanel = ({ currentQuestion, progress, loading, onSubmit, isComplete }) => {
  const [textAnswer, setTextAnswer] = useState('');

  const handleTextSubmit = () => {
    if (!textAnswer) return;
    onSubmit(currentQuestion.id, textAnswer);
    setTextAnswer('');
  };

  if (loading) return (
    <div style={{ padding: '40px', textAlign: 'center' }}>
      <div className="ai-spinner" style={{ width: '40px', height: '40px', border: '4px solid #007bff22', borderTopColor: '#007bff', borderRadius: '50%', animation: 'spin 1s linear infinite', margin: '0 auto 20px' }}></div>
      <p style={{ color: '#888' }}>AI is analyzing your requirements...</p>
      <style>{`@keyframes spin { to { transform: rotate(360deg); } }`}</style>
    </div>
  );

  if (isComplete || !currentQuestion) {
    return (
      <div className="onboarding-complete" style={{ padding: '40px', textAlign: 'center', background: 'rgba(77, 255, 77, 0.05)', borderRadius: '12px', border: '1px solid #4dff4d22' }}>
        <div style={{ fontSize: '3rem', marginBottom: '20px' }}>✅</div>
        <h3 style={{ color: '#4dff4d', marginBottom: '10px' }}>Onboarding Complete!</h3>
        <p style={{ color: '#aaa' }}>AI has analyzed your requirements and generated a personalized architectural profile.</p>
      </div>
    );
  }

  return (
    <div className="questionnaire-panel" style={{ padding: '20px', backgroundColor: 'rgba(255,255,255,0.05)', borderRadius: '12px', backdropFilter: 'blur(10px)', border: '1px solid #333' }}>
      <div className="progress-header" style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '10px', fontSize: '0.8rem', color: '#666' }}>
         <span>Phase: Requirement Gathering</span>
         <span>{Math.round(progress * 100)}%</span>
      </div>
      <div className="progress-bar" style={{ width: '100%', height: '4px', backgroundColor: '#333', marginBottom: '30px', borderRadius: '2px' }}>
        <div style={{ width: `${progress * 100}%`, height: '100%', backgroundColor: '#007bff', transition: 'width 0.3s', borderRadius: '2px' }}></div>
      </div>
      
      <h4 style={{ color: '#007bff', fontSize: '0.9rem', marginBottom: '10px', textTransform: 'uppercase', letterSpacing: '1px' }}>{currentQuestion.category || 'Lifestyle'}</h4>
      <h2 style={{ marginBottom: '30px', lineHeight: '1.4' }}>{currentQuestion.text}</h2>

      {currentQuestion.options ? (
        <div style={{ display: 'grid', gap: '12px' }}>
          {currentQuestion.options.map(opt => (
            <button 
              key={opt}
              onClick={() => onSubmit(currentQuestion.id, opt)}
              className="option-button"
              style={{ 
                padding: '18px', 
                textAlign: 'left', 
                border: '1px solid #444', 
                borderRadius: '10px',
                background: 'rgba(255,255,255,0.02)',
                color: 'white',
                cursor: 'pointer',
                transition: 'all 0.2s',
                fontSize: '1rem'
              }}
              onMouseOver={(e) => { e.currentTarget.style.background = '#007bff22'; e.currentTarget.style.borderColor = '#007bff'; }}
              onMouseOut={(e) => { e.currentTarget.style.background = 'rgba(255,255,255,0.02)'; e.currentTarget.style.borderColor = '#444'; }}
            >
              {opt}
            </button>
          ))}
        </div>
      ) : (
        <div>
          <input 
            type="text" 
            value={textAnswer}
            onChange={(e) => setTextAnswer(e.target.value)}
            placeholder="Type your answer here..."
            style={{ width: '100%', padding: '18px', borderRadius: '10px', border: '1px solid #444', backgroundColor: '#222', color: 'white', fontSize: '1rem', outline: 'none' }}
            onKeyPress={(e) => e.key === 'Enter' && handleTextSubmit()}
          />
          <button 
            onClick={handleTextSubmit}
            style={{ marginTop: '15px', width: '100%', padding: '15px', backgroundColor: '#007bff', border: 'none', borderRadius: '10px', color: 'white', cursor: 'pointer', fontWeight: 'bold', fontSize: '1rem' }}
          >
            Continue
          </button>
        </div>
      )}
    </div>
  );
};

export default DynamicQuestionnairePanel;
