import React, { useState, useEffect } from 'react';
import { aiStudioApi } from '../services/aiStudioApi';
import { useGeometrySync } from '../hooks/useGeometrySync';
import { useRealtimeCompliance } from '../hooks/useRealtimeCompliance';
import { useAIRecommendations } from '../hooks/useAIRecommendations';
import { useRiskScores } from '../hooks/useRiskScores';

import LiveCompliancePanel from '../components/LiveCompliancePanel';
import AIRecommendationPanel from '../components/AIRecommendationPanel';
import RiskScoreWidget from '../components/RiskScoreWidget';
import LiveStudioConsole from '../components/LiveStudioConsole';

const InteractiveAIStudio = () => {
  const [sessionId, setSessionId] = useState(null);
  const [projectId] = useState('PROJ_' + Math.floor(Math.random() * 1000));
  const [userId] = useState('USER_123');

  // Hooks for AI logic
  const { state, status: syncStatus, sendUpdate } = useGeometrySync(sessionId);
  const { violations, loading: complianceLoading } = useRealtimeCompliance(sessionId);
  const { recommendations, loading: recsLoading } = useAIRecommendations(sessionId);
  const { riskData, loading: riskLoading } = useRiskScores(sessionId);

  // Initialize Session
  useEffect(() => {
    const init = async () => {
      try {
        const result = await aiStudioApi.startSession(projectId, userId);
        if (result.success) {
          setSessionId(result.data.session_id);
        }
      } catch (err) {
        console.error('Failed to start session:', err);
      }
    };
    init();
  }, [projectId, userId]);

  // Handle Design Actions (Mocking the studio interactions)
  const handleAddWall = () => {
    const wallId = 'wall_' + Date.now();
    sendUpdate({
      update_type: 'INCREMENTAL',
      deltas: [{
        element_id: wallId,
        element_type: 'WALL',
        action: 'ADD',
        new_data: { start: [0, 0], end: [5000, 0], thickness: 230 }
      }]
    });
  };

  const handleMoveWall = () => {
    sendUpdate({
      update_type: 'INCREMENTAL',
      deltas: [{
        element_id: 'wall_1', // Assuming wall_1 exists
        element_type: 'WALL',
        action: 'MODIFY',
        new_data: { start: [0, 0], end: [6000, 0], thickness: 230 }
      }]
    });
  };

  const handleAcceptRecommendation = (rec) => {
    console.log('Accepting recommendation:', rec);
    // In a real app, this would trigger a geometry change
  };

  if (!sessionId) {
    return <div style={{ padding: '40px', textAlign: 'center' }}>Initializing AI Studio...</div>;
  }

  return (
    <div style={{
      display: 'flex',
      flexDirection: 'column',
      height: '100vh',
      backgroundColor: '#f1f3f5',
      color: '#333',
      fontFamily: '-apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif'
    }}>
      {/* Header */}
      <div style={{
        height: '50px',
        backgroundColor: '#212529',
        color: '#fff',
        display: 'flex',
        alignItems: 'center',
        padding: '0 20px',
        justifyContent: 'space-between',
        boxShadow: '0 2px 4px rgba(0,0,0,0.2)',
        zIndex: 10
      }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: '15px' }}>
          <strong style={{ fontSize: '18px', letterSpacing: '1px' }}>AZVEN AI STUDIO</strong>
          <span style={{ fontSize: '12px', color: '#adb5bd', backgroundColor: '#343a40', padding: '2px 8px', borderRadius: '4px' }}>
            PROTOTYPE V1.0
          </span>
        </div>
        <div style={{ display: 'flex', gap: '20px', fontSize: '12px' }}>
          <div>Project: <span style={{ color: '#74c0fc' }}>{projectId}</span></div>
          <div>Status: <span style={{ color: syncStatus === 'synced' ? '#69db7c' : '#ffd43b' }}>{syncStatus.toUpperCase()}</span></div>
        </div>
      </div>

      {/* Main Workspace */}
      <div style={{ display: 'flex', flex: 1, overflow: 'hidden' }}>
        
        {/* Left Side: Compliance */}
        <LiveCompliancePanel violations={violations} loading={complianceLoading} />

        {/* Center: Design Viewport (Mock) */}
        <div style={{ flex: 1, display: 'flex', flexDirection: 'column', position: 'relative' }}>
          <div style={{ 
            flex: 1, 
            backgroundColor: '#e9ecef', 
            margin: '10px', 
            borderRadius: '8px',
            border: '1px dashed #adb5bd',
            display: 'flex',
            flexDirection: 'column',
            alignItems: 'center',
            justifyContent: 'center',
            position: 'relative',
            overflow: 'hidden'
          }}>
            {/* Viewport Overlay Controls */}
            <div style={{ position: 'absolute', top: '20px', left: '20px', display: 'flex', gap: '10px' }}>
              <button onClick={handleAddWall} style={btnStyle}>Add Wall</button>
              <button onClick={handleMoveWall} style={btnStyle}>Modify Geometry</button>
              <button style={btnStyle}>Auto-Optimize</button>
            </div>

            <div style={{ textAlign: 'center', color: '#6c757d' }}>
              <div style={{ fontSize: '48px', marginBottom: '10px' }}>📐</div>
              <p>Design Viewport</p>
              <p style={{ fontSize: '12px' }}>Interactive Geometry Canvas Placeholder</p>
              <p style={{ fontSize: '11px', fontStyle: 'italic' }}>
                {state ? `Active State: ${state.geometry?.walls?.length || 0} walls, ${state.topology?.length || 0} rooms` : 'Waiting for sync...'}
              </p>
            </div>

            {/* Violation Overlay Mock */}
            {violations.length > 0 && (
              <div style={{
                position: 'absolute',
                bottom: '20px',
                right: '20px',
                backgroundColor: 'rgba(220, 53, 69, 0.9)',
                color: '#fff',
                padding: '10px 15px',
                borderRadius: '4px',
                fontSize: '12px',
                fontWeight: 'bold',
                boxShadow: '0 4px 12px rgba(0,0,0,0.2)'
              }}>
                ⚠️ {violations.length} Critical Violations in Active Zone
              </div>
            )}
          </div>

          {/* Bottom: Console */}
          <LiveStudioConsole sessionId={sessionId} />
        </div>

        {/* Right Side: AI Panel & Risk Score */}
        <div style={{ width: '320px', display: 'flex', flexDirection: 'column', height: '100%', backgroundColor: '#fff' }}>
          <div style={{ padding: '16px', borderBottom: '1px solid #eee' }}>
            <RiskScoreWidget riskData={riskData} loading={riskLoading} />
          </div>
          <AIRecommendationPanel 
            recommendations={recommendations} 
            loading={recsLoading}
            onAccept={handleAcceptRecommendation}
            onReject={(r) => console.log('Rejecting:', r)}
          />
        </div>
      </div>
    </div>
  );
};

const btnStyle = {
  padding: '8px 12px',
  fontSize: '12px',
  backgroundColor: '#fff',
  border: '1px solid #ced4da',
  borderRadius: '4px',
  cursor: 'pointer',
  boxShadow: '0 1px 3px rgba(0,0,0,0.1)',
  fontWeight: '500'
};

export default InteractiveAIStudio;
