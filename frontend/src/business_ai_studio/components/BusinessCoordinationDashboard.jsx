import React, { useState, useEffect } from 'react';
import { businessStudioApi } from '../services/businessStudioApi';

const BusinessCoordinationDashboard = ({ sessionId }) => {
  const [coordinationState, setCoordinationState] = useState(null);
  const [revenueOpt, setRevenueOpt] = useState(null);
  const [loading, setLoading] = useState(false);

  const runOrchestration = async () => {
    setLoading(true);
    try {
      const data = { crm_stage: 'PROPOSAL', project_category: 'RESIDENTIAL_VILLA' };
      const res = await businessStudioApi.orchestrateBusiness(sessionId, data);
      setCoordinationState(res);
      
      const rev = await businessStudioApi.optimizeRevenue({ current_revenue: 12000000 });
      setRevenueOpt(rev);
    } catch (err) {
      console.error("Coordination failed:", err);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    runOrchestration();
  }, [sessionId]);

  return (
    <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '20px' }}>
      {/* Orchestration Status */}
      <div className="card" style={cardStyle}>
        <h3 style={cardTitleStyle}>Agent Orchestration & Consensus</h3>
        <div style={{ padding: '20px' }}>
          {loading ? <p>Orchestrating Agents...</p> : (
            <>
              <div style={{ marginBottom: '20px' }}>
                <div style={{ fontSize: '12px', color: '#94a3b8', marginBottom: '10px' }}>ACTIVE BUSINESS CONSENSUS</div>
                <div style={{ display: 'flex', gap: '10px', flexWrap: 'wrap' }}>
                  <AgentBadge name="CRM AI" status="SYNCED" color="#4ade80" />
                  <AgentBadge name="Marketing AI" status="SYNCED" color="#4ade80" />
                  <AgentBadge name="Proposal AI" status="ACTIVE" color="#38bdf8" />
                  <AgentBadge name="Builder AI" status="READY" color="#fbbf24" />
                </div>
              </div>
              
              <div style={logBoxStyle}>
                <div style={{ fontSize: '11px', fontWeight: 'bold', color: '#38bdf8', marginBottom: '8px' }}>MASTER COORDINATION LOG</div>
                {coordinationState?.master_trace?.logic_chain.map((step, idx) => (
                  <div key={idx} style={{ fontSize: '11px', color: '#cbd5e1', marginBottom: '4px' }}>
                    {idx + 1}. {step}
                  </div>
                ))}
              </div>

              <div style={{ marginTop: '20px' }}>
                <div style={{ fontSize: '12px', color: '#94a3b8', marginBottom: '10px' }}>EXECUTIVE DECISIONS</div>
                {coordinationState?.master_trace?.decisions.map((dec, idx) => (
                  <div key={idx} style={{ padding: '8px', backgroundColor: 'rgba(56, 189, 248, 0.1)', borderRadius: '4px', fontSize: '11px', borderLeft: '3px solid #38bdf8', marginBottom: '5px' }}>
                    {dec}
                  </div>
                ))}
              </div>
            </>
          )}
        </div>
      </div>

      {/* Revenue Optimization */}
      <div className="card" style={cardStyle}>
        <h3 style={cardTitleStyle}>Cross-Agent Revenue Optimization</h3>
        <div style={{ padding: '20px' }}>
          {revenueOpt && (
            <>
              <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '20px' }}>
                <div style={{ textAlign: 'center' }}>
                  <div style={{ fontSize: '10px', color: '#94a3b8' }}>CURRENT FORECAST</div>
                  <div style={{ fontSize: '24px', fontWeight: 'bold', color: '#cbd5e1' }}>₹{(revenueOpt.current_revenue_state / 10000000).toFixed(2)}Cr</div>
                </div>
                <div style={{ alignSelf: 'center', fontSize: '24px' }}>→</div>
                <div style={{ textAlign: 'center' }}>
                  <div style={{ fontSize: '10px', color: '#94a3b8' }}>OPTIMIZED POTENTIAL</div>
                  <div style={{ fontSize: '24px', fontWeight: 'bold', color: '#4ade80' }}>₹{(revenueOpt.optimized_revenue_forecast / 10000000).toFixed(2)}Cr</div>
                </div>
              </div>

              <div style={{ marginBottom: '20px' }}>
                <h4 style={{ fontSize: '12px', color: '#cbd5e1', marginBottom: '10px' }}>Recommended Strategies</h4>
                {revenueOpt.optimization_strategies.map((strat, idx) => (
                  <div key={idx} style={{ display: 'flex', alignItems: 'center', gap: '10px', marginBottom: '8px', fontSize: '11px' }}>
                    <span style={{ color: '#4ade80' }}>✔</span> {strat}
                  </div>
                ))}
              </div>

              <div>
                <h4 style={{ fontSize: '12px', color: '#cbd5e1', marginBottom: '10px' }}>Impact Analysis</h4>
                <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '10px' }}>
                   <div style={statBoxStyle}>
                      <div style={{ fontSize: '9px', color: '#94a3b8' }}>ROI IMPACT</div>
                      <div style={{ fontSize: '14px', fontWeight: 'bold', color: '#38bdf8' }}>+{revenueOpt.impact_factors.Campaign_ROI}x</div>
                   </div>
                   <div style={statBoxStyle}>
                      <div style={{ fontSize: '9px', color: '#94a3b8' }}>LEAD QUALITY</div>
                      <div style={{ fontSize: '14px', fontWeight: 'bold', color: '#38bdf8' }}>+{revenueOpt.impact_factors.Lead_Quality * 100}%</div>
                   </div>
                </div>
              </div>
            </>
          )}
        </div>
      </div>

      {/* Executive Reasoning Trace */}
      <div className="card" style={{ ...cardStyle, gridColumn: 'span 2' }}>
        <h3 style={cardTitleStyle}>Executive Strategic Reasoning (Federated Trace)</h3>
        <div style={{ padding: '20px' }}>
          {coordinationState?.executive_reasoning && (
            <div style={{ display: 'grid', gridTemplateColumns: '1fr 300px', gap: '40px' }}>
              <div>
                <div style={{ fontSize: '16px', fontWeight: 'bold', color: '#38bdf8', marginBottom: '10px' }}>{coordinationState.executive_reasoning.executive_summary}</div>
                <div style={{ fontSize: '12px', color: '#cbd5e1', lineHeight: '1.6', marginBottom: '20px' }}>
                   The multi-agent coordination layer has finalized the current growth cycle. Strategic rationale involves cross-domain optimization between {coordinationState.executive_reasoning.involved_business_domains.join(", ")}.
                </div>
                <div style={{ display: 'flex', flexDirection: 'column', gap: '10px' }}>
                  {coordinationState.executive_reasoning.strategic_rationale.map((rat, idx) => (
                    <div key={idx} style={{ display: 'flex', gap: '15px', alignItems: 'flex-start' }}>
                       <div style={{ width: '20px', height: '20px', borderRadius: '50%', backgroundColor: 'rgba(56, 189, 248, 0.2)', color: '#38bdf8', display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: '10px', flexShrink: 0 }}>{idx + 1}</div>
                       <div style={{ fontSize: '12px', color: '#94a3b8' }}>{rat}</div>
                    </div>
                  ))}
                </div>
              </div>
              <div style={{ borderLeft: '1px solid rgba(255,255,255,0.05)', paddingLeft: '30px' }}>
                 <div style={{ textAlign: 'center', marginBottom: '20px' }}>
                    <div style={{ fontSize: '10px', color: '#94a3b8' }}>GROWTH IMPACT SCORE</div>
                    <div style={{ fontSize: '48px', fontWeight: 'bold', color: '#38bdf8' }}>{coordinationState.executive_reasoning.growth_impact_score}</div>
                    <div style={{ height: '4px', backgroundColor: 'rgba(255,255,255,0.05)', borderRadius: '2px', marginTop: '10px' }}>
                       <div style={{ width: `${coordinationState.executive_reasoning.growth_impact_score}%`, height: '100%', backgroundColor: '#38bdf8', borderRadius: '2px' }}></div>
                    </div>
                 </div>
                 <div style={statBoxStyle}>
                    <div style={{ fontSize: '9px', color: '#94a3b8' }}>RISK ASSESSMENT</div>
                    <div style={{ fontSize: '12px', color: '#4ade80', fontWeight: 'bold' }}>{coordinationState.executive_reasoning.risk_assessment}</div>
                 </div>
              </div>
            </div>
          )}
        </div>
      </div>
      
      <div style={{ gridColumn: 'span 2', display: 'flex', justifyContent: 'center', padding: '20px' }}>
         <button onClick={runOrchestration} style={refreshBtnStyle}>🔄 Recalculate Global Coordination</button>
      </div>
    </div>
  );
};

const AgentBadge = ({ name, status, color }) => (
  <div style={{
    padding: '4px 10px',
    borderRadius: '4px',
    backgroundColor: 'rgba(255,255,255,0.03)',
    border: `1px solid ${color}33`,
    display: 'flex',
    alignItems: 'center',
    gap: '8px'
  }}>
    <div style={{ width: '6px', height: '6px', borderRadius: '50%', backgroundColor: color }}></div>
    <span style={{ fontSize: '10px', color: '#cbd5e1' }}>{name}:</span>
    <span style={{ fontSize: '9px', fontWeight: 'bold', color }}>{status}</span>
  </div>
);

const logBoxStyle = {
  backgroundColor: 'rgba(15, 23, 42, 0.4)',
  padding: '12px',
  borderRadius: '6px',
  border: '1px solid rgba(255, 255, 255, 0.05)',
  fontFamily: 'monospace'
};

const statBoxStyle = {
  padding: '12px',
  backgroundColor: 'rgba(255,255,255,0.03)',
  borderRadius: '8px',
  border: '1px solid rgba(255,255,255,0.05)',
  marginBottom: '10px'
};

const cardStyle = {
  backgroundColor: 'rgba(30, 41, 59, 0.5)',
  backdropFilter: 'blur(10px)',
  border: '1px solid rgba(255, 255, 255, 0.1)',
  borderRadius: '12px',
  overflow: 'hidden'
};

const cardTitleStyle = {
  fontSize: '14px',
  fontWeight: '600',
  padding: '15px',
  borderBottom: '1px solid rgba(255, 255, 255, 0.05)',
  margin: 0,
  color: '#cbd5e1'
};

const refreshBtnStyle = {
  padding: '10px 25px',
  backgroundColor: '#38bdf8',
  border: 'none',
  borderRadius: '6px',
  color: '#0f172a',
  fontWeight: 'bold',
  cursor: 'pointer'
};

export default BusinessCoordinationDashboard;
