import React, { useState } from 'react';
import { useBusinessData } from '../hooks/useBusinessData';
import { useBusinessRealtime } from '../hooks/useBusinessRealtime';

// Sub-components (to be created)
import MarketingDashboard from '../components/MarketingDashboard';
import CRMPipelineVisualization from '../components/CRMPipelineVisualization';
import ProposalGenerationDashboard from '../components/ProposalGenerationDashboard';
import BusinessKPIDashboard from '../components/BusinessKPIDashboard';
import ExecutiveBusinessCommandCenter from '../components/ExecutiveBusinessCommandCenter';
import ClientCommunicationCenter from '../components/ClientCommunicationCenter';
import BusinessTraceViewer from '../components/BusinessTraceViewer';
import RealtimeBusinessActivityFeed from '../components/RealtimeBusinessActivityFeed';
import BusinessCoordinationDashboard from '../components/BusinessCoordinationDashboard';

import PortfolioStudio from '../components/PortfolioStudio';
import PresentationBuilder from '../components/PresentationBuilder';

const BusinessStudioDashboard = () => {
  const [activeTab, setActiveTab] = useState('executive');
  const [sessionId] = useState('BUS_SESS_' + Math.floor(Math.random() * 10000));
  
  const { marketing, crm, proposals, executive, loading, error, refresh } = useBusinessData();
  const { events, kpis, alerts, health } = useBusinessRealtime(sessionId);

  const renderContent = () => {
    switch (activeTab) {
      case 'executive':
        return <ExecutiveBusinessCommandCenter health={health} alerts={alerts} executive={executive} kpis={kpis} />;
      case 'marketing':
        return <MarketingDashboard marketing={marketing} />;
      case 'crm':
        return <CRMPipelineVisualization crm={crm} />;
      case 'proposals':
        return <ProposalGenerationDashboard proposals={proposals} />;
      case 'portfolio':
        return <PortfolioStudio />;
      case 'presentation':
        return <PresentationBuilder />;
      case 'analytics':
        return <BusinessKPIDashboard kpis={kpis} executive={executive} />;
      case 'coordination':
        return <BusinessCoordinationDashboard sessionId={sessionId} />;
      case 'communication':
        return <ClientCommunicationCenter />;
      case 'traces':
        return <BusinessTraceViewer />;
      default:
        return <ExecutiveBusinessCommandCenter health={health} alerts={alerts} executive={executive} kpis={kpis} />;
    }
  };

  return (
    <div className="business-studio-container" style={{
      display: 'flex',
      height: '100vh',
      backgroundColor: '#0f172a',
      color: '#f8fafc',
      fontFamily: 'Inter, sans-serif',
      overflow: 'hidden'
    }}>
      {/* Sidebar */}
      <div className="sidebar" style={{
        width: '260px',
        backgroundColor: 'rgba(30, 41, 59, 0.7)',
        backdropFilter: 'blur(10px)',
        borderRight: '1px solid rgba(255, 255, 255, 0.1)',
        display: 'flex',
        flexDirection: 'column',
        padding: '20px'
      }}>
        <div style={{ marginBottom: '30px' }}>
          <h2 style={{ fontSize: '20px', fontWeight: 'bold', color: '#38bdf8' }}>Azven Business AI</h2>
          <p style={{ fontSize: '10px', color: '#94a3b8' }}>INTELLIGENT OPERATIONS v2.0</p>
        </div>

        <nav style={{ flex: 1, overflowY: 'auto' }}>
          <ul style={{ listStyle: 'none', padding: 0 }}>
            <NavItem label="Executive Overview" active={activeTab === 'executive'} onClick={() => setActiveTab('executive')} icon="📊" />
            <NavItem label="Marketing Studio" active={activeTab === 'marketing'} onClick={() => setActiveTab('marketing')} icon="📢" />
            <NavItem label="CRM Pipeline" active={activeTab === 'crm'} onClick={() => setActiveTab('crm')} icon="🤝" />
            <NavItem label="Proposals & Sales" active={activeTab === 'proposals'} onClick={() => setActiveTab('proposals')} icon="📄" />
            <NavItem label="Portfolio Studio" active={activeTab === 'portfolio'} onClick={() => setActiveTab('portfolio')} icon="🎨" />
            <NavItem label="Presentation Builder" active={activeTab === 'presentation'} onClick={() => setActiveTab('presentation')} icon="📽️" />
            <NavItem label="Agent Coordination" active={activeTab === 'coordination'} onClick={() => setActiveTab('coordination')} icon="🤖" />
            <NavItem label="KPI & Analytics" active={activeTab === 'analytics'} onClick={() => setActiveTab('analytics')} icon="📈" />
            <NavItem label="Communication" active={activeTab === 'communication'} onClick={() => setActiveTab('communication')} icon="💬" />
            <NavItem label="Trace Viewer" active={activeTab === 'traces'} onClick={() => setActiveTab('traces')} icon="🔍" />
          </ul>
        </nav>

        <div style={{
          padding: '15px',
          backgroundColor: 'rgba(255, 255, 255, 0.05)',
          borderRadius: '8px',
          fontSize: '12px'
        }}>
          <div>System Health: <span style={{ color: health === 'STABLE' ? '#4ade80' : health === 'WARNING' ? '#fbbf24' : '#f87171' }}>{health}</span></div>
          <div style={{ marginTop: '5px' }}>Session: {sessionId}</div>
        </div>
      </div>

      {/* Main Content Area */}
      <div style={{ flex: 1, display: 'flex', flexDirection: 'column', overflow: 'hidden' }}>
        {/* Header */}
        <header style={{
          height: '64px',
          backgroundColor: 'rgba(15, 23, 42, 0.8)',
          backdropFilter: 'blur(8px)',
          borderBottom: '1px solid rgba(255, 255, 255, 0.1)',
          display: 'flex',
          alignItems: 'center',
          padding: '0 30px',
          justifyContent: 'space-between'
        }}>
          <h1 style={{ fontSize: '18px', fontWeight: '600' }}>
            {activeTab.charAt(0).toUpperCase() + activeTab.slice(1)} Studio
          </h1>
          <div style={{ display: 'flex', gap: '15px', alignItems: 'center' }}>
            <button onClick={refresh} style={refreshBtnStyle}>🔄 Refresh</button>
            <div style={{ width: '32px', height: '32px', backgroundColor: '#38bdf8', borderRadius: '50%', display: 'flex', alignItems: 'center', justifyContent: 'center', fontWeight: 'bold' }}>A</div>
          </div>
        </header>

        {/* Workspace */}
        <main style={{ flex: 1, padding: '30px', overflowY: 'auto', position: 'relative' }}>
          {loading ? (
            <div style={{ display: 'flex', justifyContent: 'center', alignItems: 'center', height: '100%' }}>
              <div className="loader">Loading Intelligence...</div>
            </div>
          ) : error ? (
            <div style={{ color: '#f87171', padding: '20px', border: '1px solid #ef4444', borderRadius: '8px', backgroundColor: 'rgba(239, 68, 68, 0.1)' }}>
              Error: {error}
            </div>
          ) : (
            renderContent()
          )}
        </main>

        {/* Real-time Activity Footer */}
        <footer style={{
          height: '40px',
          backgroundColor: '#020617',
          borderTop: '1px solid rgba(255, 255, 255, 0.1)',
          display: 'flex',
          alignItems: 'center',
          padding: '0 20px',
          fontSize: '11px',
          color: '#64748b'
        }}>
          <div style={{ marginRight: '20px' }}>● LIVE FEED</div>
          <div style={{ flex: 1, overflow: 'hidden', whiteSpace: 'nowrap', textOverflow: 'ellipsis' }}>
            {events.length > 0 ? `Latest Event: [${events[0].type}] ${JSON.stringify(events[0].payload)}` : 'Waiting for business events...'}
          </div>
        </footer>
      </div>

      {/* Real-time Overlay (Alerts) */}
      <RealtimeBusinessActivityFeed events={events} />
    </div>
  );
};

const NavItem = ({ label, active, onClick, icon }) => (
  <li 
    onClick={onClick}
    style={{
      padding: '12px 15px',
      marginBottom: '8px',
      borderRadius: '8px',
      cursor: 'pointer',
      backgroundColor: active ? 'rgba(56, 189, 248, 0.2)' : 'transparent',
      color: active ? '#38bdf8' : '#94a3b8',
      display: 'flex',
      alignItems: 'center',
      gap: '12px',
      transition: 'all 0.2s ease',
      border: active ? '1px solid rgba(56, 189, 248, 0.3)' : '1px solid transparent'
    }}
  >
    <span>{icon}</span>
    <span style={{ fontWeight: active ? '600' : '400' }}>{label}</span>
  </li>
);

const refreshBtnStyle = {
  backgroundColor: 'transparent',
  border: '1px solid rgba(255, 255, 255, 0.2)',
  color: '#cbd5e1',
  padding: '6px 12px',
  borderRadius: '4px',
  fontSize: '12px',
  cursor: 'pointer'
};

export default BusinessStudioDashboard;
