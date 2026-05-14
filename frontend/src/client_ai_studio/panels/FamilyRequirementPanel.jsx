import React from 'react';

const FamilyRequirementPanel = ({ profile }) => {
  const family = profile?.family_structure || {};
  
  return (
    <div className="family-panel" style={{ padding: '15px', background: 'rgba(255,255,255,0.03)', borderRadius: '12px' }}>
      <h3 style={{ borderBottom: '1px solid #333', paddingBottom: '10px', marginBottom: '15px' }}>Family Intelligence</h3>
      
      <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '15px' }}>
        <div style={{ padding: '10px', background: '#222', borderRadius: '8px', textAlign: 'center' }}>
          <div style={{ fontSize: '0.8rem', color: '#888' }}>Total Members</div>
          <div style={{ fontSize: '1.2rem', fontWeight: 'bold' }}>{family.total_members || 0}</div>
        </div>
        <div style={{ padding: '10px', background: '#222', borderRadius: '8px', textAlign: 'center' }}>
          <div style={{ fontSize: '0.8rem', color: '#888' }}>Kids</div>
          <div style={{ fontSize: '1.2rem', fontWeight: 'bold' }}>{family.kid_count || 0}</div>
        </div>
      </div>

      <div className="care-needs" style={{ marginTop: '20px' }}>
        <h4 style={{ fontSize: '0.9rem', color: '#888', marginBottom: '10px' }}>Special Care Analysis</h4>
        <div style={{ display: 'grid', gap: '8px' }}>
          <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: '0.85rem' }}>
            <span>Elderly Care:</span>
            <span style={{ color: family.has_elderly ? '#4dff4d' : '#444' }}>{family.has_elderly ? 'REQUIRED' : 'NONE'}</span>
          </div>
          <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: '0.85rem' }}>
            <span>Child Safety:</span>
            <span style={{ color: family.kid_count > 0 ? '#4dff4d' : '#444' }}>{family.kid_count > 0 ? 'HIGH PRIORITY' : 'STANDARD'}</span>
          </div>
          <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: '0.85rem' }}>
            <span>Pet Friendly:</span>
            <span style={{ color: family.has_pets ? '#4dff4d' : '#444' }}>{family.has_pets ? 'ACTIVE' : 'NONE'}</span>
          </div>
        </div>
      </div>
    </div>
  );
};

export default FamilyRequirementPanel;
