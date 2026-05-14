import React from 'react';

const SuggestionCard = ({ suggestion, onAccept, onReject }) => {
  const { title, description, priority, category, impact } = suggestion;

  const priorityColor = {
    HIGH: '#ff4d4d',
    MEDIUM: '#ffa64d',
    LOW: '#4d94ff'
  }[priority] || '#ccc';

  return (
    <div style={{
      border: `1px solid ${priorityColor}`,
      borderRadius: '8px',
      padding: '12px',
      marginBottom: '12px',
      backgroundColor: '#fff',
      boxShadow: '0 2px 4px rgba(0,0,0,0.05)'
    }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '8px' }}>
        <span style={{ 
          fontSize: '10px', 
          fontWeight: 'bold', 
          textTransform: 'uppercase',
          color: priorityColor,
          padding: '2px 6px',
          borderRadius: '4px',
          backgroundColor: `${priorityColor}11`
        }}>
          {priority}
        </span>
        <span style={{ fontSize: '10px', color: '#666' }}>{category}</span>
      </div>
      <h4 style={{ margin: '0 0 8px 0', fontSize: '14px', color: '#333' }}>{title}</h4>
      <p style={{ margin: '0 0 12px 0', fontSize: '12px', color: '#666', lineHeight: '1.4' }}>
        {description}
      </p>
      {impact && (
        <div style={{ fontSize: '11px', color: '#28a745', marginBottom: '12px', fontStyle: 'italic' }}>
          Expected Impact: {impact}
        </div>
      )}
      <div style={{ display: 'flex', gap: '8px' }}>
        <button 
          onClick={() => onAccept(suggestion)}
          style={{
            flex: 1,
            padding: '6px',
            fontSize: '11px',
            backgroundColor: '#007bff',
            color: '#fff',
            border: 'none',
            borderRadius: '4px',
            cursor: 'pointer'
          }}
        >
          Accept
        </button>
        <button 
          onClick={() => onReject(suggestion)}
          style={{
            flex: 1,
            padding: '6px',
            fontSize: '11px',
            backgroundColor: '#f8f9fa',
            color: '#333',
            border: '1px solid #ddd',
            borderRadius: '4px',
            cursor: 'pointer'
          }}
        >
          Ignore
        </button>
      </div>
    </div>
  );
};

export default SuggestionCard;
