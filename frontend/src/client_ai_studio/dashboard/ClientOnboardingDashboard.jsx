import { useState } from 'react';
import DynamicQuestionnairePanel from '../onboarding/DynamicQuestionnairePanel';
import LifestyleVisualizationPanel from '../visualization/LifestyleVisualizationPanel';
import BudgetVisualizationPanel from '../visualization/BudgetVisualizationPanel';
import FamilyRequirementPanel from '../panels/FamilyRequirementPanel';
import RequirementEvolutionTimeline from '../visualization/RequirementEvolutionTimeline';
import ClientRecommendationConsole from '../panels/ClientRecommendationConsole';
import CoordinationDashboard from '../coordination/CoordinationDashboard';
import { useClientAi } from '../hooks/useClientAi';

const ClientOnboardingDashboard = () => {
  const [sessionId] = useState(`session_${Math.floor(Math.random() * 1000000)}`);
  const {
    profile,
    financialData,
    recommendationBundle,
    currentQuestion,
    progress,
    loading,
    status,
    isComplete,
    evolutionEvents,
    coordinationState,
    submitAnswer
  } = useClientAi(sessionId);

  return (
    <div className="client-studio-dashboard" style={{ display: 'grid', gridTemplateColumns: '1fr 400px', height: 'calc(100vh - 100px)', color: 'white', backgroundColor: '#111' }}>
      <div className="main-content" style={{ padding: '30px', overflowY: 'auto' }}>
        <header style={{ marginBottom: '40px', display: 'flex', justifyContent: 'space-between', alignItems: 'flex-end' }}>
          <div>
            <h1 style={{ fontSize: '2.5rem', marginBottom: '10px' }}>Client AI Studio</h1>
            <p style={{ color: '#888' }}>Guided architectural requirement intelligence.</p>
          </div>
          {status && (
            <div style={{ padding: '8px 16px', background: '#007bff22', border: '1px solid #007bff44', borderRadius: '20px', fontSize: '0.85rem', color: '#007bff' }}>
               AI Status: {status}
            </div>
          )}
        </header>

        <div style={{ display: 'grid', gridTemplateColumns: '450px 1fr', gap: '30px' }}>
          <div style={{ display: 'flex', flexDirection: 'column', gap: '30px' }}>
            <section className="onboarding-section">
              <h3 style={{ marginBottom: '20px', color: '#007bff' }}>Interactive Onboarding</h3>
              <DynamicQuestionnairePanel 
                currentQuestion={currentQuestion} 
                progress={progress}
                loading={loading}
                onSubmit={submitAnswer}
                isComplete={isComplete}
              />
            </section>
            <RequirementEvolutionTimeline events={evolutionEvents} />
          </div>

          <section className="intelligence-section" style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '30px', alignContent: 'start' }}>
             <LifestyleVisualizationPanel profile={profile} />
             <FamilyRequirementPanel profile={profile} />
             <div style={{ gridColumn: 'span 2' }}>
                <BudgetVisualizationPanel financialData={financialData} />
             </div>
             <div style={{ gridColumn: 'span 2' }}>
                <CoordinationDashboard session_id={sessionId} coordinationState={coordinationState} />
             </div>
          </section>
        </div>
      </div>

      <aside className="sidebar" style={{ backgroundColor: '#161616', overflowY: 'auto' }}>
        <ClientRecommendationConsole bundle={recommendationBundle} />
      </aside>
    </div>
  );
};

export default ClientOnboardingDashboard;
