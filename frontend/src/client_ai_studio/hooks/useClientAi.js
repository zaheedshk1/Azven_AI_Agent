import { useState, useEffect, useCallback, useRef } from 'react';
import { ClientAIWorkflowManager } from '../workflow/ClientAIWorkflowManager';
import { ClientAIStudioSocketManager } from '../websocket/ClientAIStudioSocketManager';

export const useClientAi = (sessionId) => {
  const [state, setState] = useState({
    profile: null,
    financialData: null,
    emotionalData: null,
    recommendationBundle: null,
    currentQuestion: null,
    progress: 0,
    loading: false,
    status: '',
    error: null,
    isComplete: false,
    evolutionEvents: [],
    coordinationState: {
      intent: null,
      conflicts: [],
      traces: []
    }
  });

  const workflowRef = useRef(null);
  const socketRef = useRef(null);

  const handleStateUpdate = useCallback((delta) => {
    setState(prev => {
      const newState = { ...prev, ...delta };
      
      // Track evolution events if profile changes
      if (delta.profile && JSON.stringify(delta.profile) !== JSON.stringify(prev.profile)) {
        newState.evolutionEvents = [
          ...prev.evolutionEvents,
          {
            timestamp: new Date().toISOString(),
            title: delta.isComplete ? "Onboarding Finalized" : "Requirement Refinement",
            description: delta.isComplete 
              ? "All requirements successfully mapped to architectural intelligence."
              : `Profile updated with ${delta.profile.lifestyle?.length || 0} lifestyle tags.`
          }
        ];
      }
      
      return newState;
    });
  }, []);

  const handleSocketMessage = useCallback((data) => {
    console.log('Received WebSocket message:', data);
    if (data.type === 'ANALYSIS_UPDATE') {
      handleStateUpdate(data.data);
    } else if (data.type === 'INTENT_UPDATED') {
      setState(prev => ({
        ...prev,
        coordinationState: { ...prev.coordinationState, intent: data.data }
      }));
    } else if (data.type === 'CONFLICTS_RESOLVED') {
      setState(prev => ({
        ...prev,
        coordinationState: { ...prev.coordinationState, conflicts: data.data }
      }));
    } else if (data.type === 'REQUIREMENT_PROPAGATED' || data.type === 'PREFERENCES_SYNCED' || data.type === 'OPTIMIZATION_STARTED') {
      // These usually come with traces or trigger updates that will be reflected in next state fetch
      // For now, we'll just track that something happened if needed
    }
    
    // Always fetch latest traces if it's a coordination event
    if (data.type.startsWith('INTENT') || data.type.startsWith('CONFLICT') || data.type.startsWith('REQUIREMENT') || data.type.startsWith('PREFERENCES') || data.type.startsWith('OPTIMIZATION')) {
       // Ideally we'd have a trace in the message, but we can also fetch if needed.
       // The backend orchestrator coordinate_onboarding_update returns traces in the direct API call.
    }
  }, [handleStateUpdate]);

  useEffect(() => {
    if (!sessionId) return;

    workflowRef.current = new ClientAIWorkflowManager(sessionId, handleStateUpdate);
    socketRef.current = new ClientAIStudioSocketManager(sessionId, handleSocketMessage);

    socketRef.current.connect();
    workflowRef.current.start();

    return () => {
      if (socketRef.current) socketRef.current.disconnect();
    };
  }, [sessionId, handleStateUpdate, handleSocketMessage]);

  const submitAnswer = async (questionId, answer) => {
    if (workflowRef.current) {
      await workflowRef.current.processAnswer(questionId, answer);
    }
  };

  return {
    ...state,
    submitAnswer
  };
};
