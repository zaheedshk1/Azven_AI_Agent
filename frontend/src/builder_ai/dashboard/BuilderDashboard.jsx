import React, { useState, useEffect } from 'react';
import { useBuilderRealtime } from '../hooks/useBuilderRealtime';
import { builderStudioService } from '../services/builderStudioService';
import SiteHealthWidget from '../components/SiteHealthWidget';
import LiveExecutionFeed from '../components/LiveExecutionFeed';
import AIRecommendationPanel from '../components/AIRecommendationPanel';
import ConstructionAlertCenter from '../components/ConstructionAlertCenter';
import SiteProgressVisualization from '../components/SiteProgressVisualization';
import ContractorCoordinationConsole from '../components/ContractorCoordinationConsole';
import ConstructionWorkflowTimeline from '../components/ConstructionWorkflowTimeline';
import ExecutionDependencyGraph from '../components/ExecutionDependencyGraph';
import ExecutionTraceViewer from '../components/ExecutionTraceViewer';
import MaterialSchedulingDashboard from '../components/MaterialSchedulingDashboard';
import SiteLogisticsVisualization from '../components/SiteLogisticsVisualization';
import RecoveryPlanningPanel from '../components/RecoveryPlanningPanel';
import LaborAllocationPanel from '../components/LaborAllocationPanel';
import MultiZoneExecutionTracker from '../components/MultiZoneExecutionTracker';
import DelayRiskDashboard from '../components/DelayRiskDashboard';
import LiveMilestoneMonitoringUI from '../components/LiveMilestoneMonitoringUI';
import MultiAgentCoordinationDashboard from '../components/MultiAgentCoordinationDashboard';
import AgentSynchronizationPanel from '../components/AgentSynchronizationPanel';
import CrossAgentDependencyViewer from '../components/CrossAgentDependencyViewer';
import ExecutionConsensusVisualization from '../components/ExecutionConsensusVisualization';
import ConstructionOrchestrationConsole from '../components/ConstructionOrchestrationConsole';

const BuilderDashboard = ({ session_id = 'default' }) => {
    const { events, lastEvent } = useBuilderRealtime(session_id);
    const [dashboardData, setDashboardData] = useState(null);
    const [coordinationData, setCoordinationData] = useState(null);
    const [loading, setLoading] = useState(true);
    const [activeTab, setActiveTab] = useState('overview'); // 'overview', 'logistics', 'workforce', 'zones', 'risk', 'milestones', 'coordination', 'recovery', 'traces'

    useEffect(() => {
        const fetchInitialData = async () => {
            try {
                const [dash, coord] = await Promise.all([
                    builderStudioService.getDashboardLive(session_id),
                    builderStudioService.getMultiAgentDashboard(session_id)
                ]);
                setDashboardData(dash);
                setCoordinationData(coord);
            } catch (err) {
                console.error("Failed to fetch initial data", err);
            } finally {
                setLoading(false);
            }
        };
        fetchInitialData();
    }, [session_id]);

    useEffect(() => {
        if (lastEvent) {
            builderStudioService.getDashboardLive(session_id).then(setDashboardData);
            builderStudioService.getMultiAgentDashboard(session_id).then(setCoordinationData);
        }
    }, [lastEvent, session_id]);

    if (loading) return <div className="text-white p-10 font-black animate-pulse uppercase tracking-widest">Initialising AI Construction Core...</div>;

    const tabs = ['overview', 'logistics', 'workforce', 'zones', 'risk', 'milestones', 'coordination', 'recovery', 'traces'];

    return (
        <div className="bg-slate-950 min-h-screen text-slate-100 p-6 font-sans selection:bg-blue-500/30">
            <header className="flex flex-col md:flex-row justify-between items-start md:items-center mb-8 gap-6 border-b border-slate-800 pb-6">
                <div>
                    <h1 className="text-4xl font-black bg-gradient-to-br from-white via-slate-200 to-slate-500 bg-clip-text text-transparent tracking-tighter mb-2">
                        Azven Builder AI Studio
                    </h1>
                    <div className="flex items-center gap-4 text-[10px] font-bold text-slate-500 uppercase tracking-widest">
                        <span className="flex items-center gap-1">
                            <span className="w-1.5 h-1.5 bg-emerald-500 rounded-full animate-ping"></span>
                            Live Site Connected
                        </span>
                        <span>Session: {session_id}</span>
                    </div>
                </div>
                <SiteHealthWidget health={dashboardData?.site_health} />
            </header>

            {/* Tab Navigation */}
            <div className="flex flex-wrap gap-1 mb-8 bg-slate-900/50 p-1 rounded-xl border border-slate-800 w-fit backdrop-blur-xl">
                {tabs.map((tab) => (
                    <button
                        key={tab}
                        onClick={() => setActiveTab(tab)}
                        className={`px-6 py-2.5 rounded-lg text-[10px] font-black uppercase tracking-widest transition-all ${
                            activeTab === tab 
                            ? 'bg-blue-600 text-white shadow-[0_0_20px_rgba(37,99,235,0.4)]' 
                            : 'text-slate-500 hover:text-slate-300 hover:bg-slate-800'
                        }`}
                    >
                        {tab}
                    </button>
                ))}
            </div>

            <div className="grid grid-cols-1 lg:grid-cols-4 gap-8">
                {/* Main Content Area */}
                <div className="lg:col-span-3 space-y-8">
                    {activeTab === 'overview' && (
                        <>
                            <section className="bg-slate-900/40 backdrop-blur-2xl border border-white/5 rounded-3xl p-8 shadow-2xl relative overflow-hidden group">
                                <div className="absolute top-0 right-0 w-64 h-64 bg-blue-500/5 blur-[100px] rounded-full pointer-events-none group-hover:bg-blue-500/10 transition-colors"></div>
                                <h2 className="text-xs font-black uppercase tracking-[0.3em] text-slate-500 mb-8 flex items-center gap-4">
                                    <span className="h-px w-8 bg-slate-800"></span>
                                    Site Progress Metrics
                                </h2>
                                <SiteProgressVisualization data={dashboardData?.progress} />
                            </section>

                            <div className="grid grid-cols-1 md:grid-cols-2 gap-8">
                                <section className="bg-slate-900/40 backdrop-blur-2xl border border-white/5 rounded-3xl p-8 shadow-2xl">
                                    <h2 className="text-xs font-black uppercase tracking-[0.3em] text-slate-500 mb-8 flex items-center gap-4">
                                        <span className="h-px w-8 bg-slate-800"></span>
                                        Workflow Timeline
                                    </h2>
                                    <ConstructionWorkflowTimeline timeline={dashboardData?.timeline} />
                                </section>
                                <section className="bg-slate-900/40 backdrop-blur-2xl border border-white/5 rounded-3xl p-8 shadow-2xl">
                                    <h2 className="text-xs font-black uppercase tracking-[0.3em] text-slate-500 mb-8 flex items-center gap-4">
                                        <span className="h-px w-8 bg-slate-800"></span>
                                        Execution Dependencies
                                    </h2>
                                    <ExecutionDependencyGraph dependencies={dashboardData?.dependencies} />
                                </section>
                            </div>

                            <section className="bg-slate-900/40 backdrop-blur-2xl border border-white/5 rounded-3xl p-8 shadow-2xl min-h-[400px]">
                                <h2 className="text-xs font-black uppercase tracking-[0.3em] text-slate-500 mb-8 flex items-center gap-4">
                                    <span className="h-px w-8 bg-slate-800"></span>
                                    Contractor Coordination Console
                                </h2>
                                <ContractorCoordinationConsole contractors={dashboardData?.contractors} />
                            </section>
                        </>
                    )}

                    {activeTab === 'logistics' && (
                        <div className="grid grid-cols-1 md:grid-cols-2 gap-8 animate-in fade-in slide-in-from-bottom-4 duration-700">
                            <section className="bg-slate-900/40 backdrop-blur-2xl border border-white/5 rounded-3xl p-8 shadow-2xl">
                                <h2 className="text-xs font-black uppercase tracking-[0.3em] text-slate-500 mb-8 flex items-center gap-4">
                                    <span className="h-px w-8 bg-slate-800"></span>
                                    Material Schedule
                                </h2>
                                <MaterialSchedulingDashboard materials={dashboardData?.materials} />
                            </section>
                            <section className="bg-slate-900/40 backdrop-blur-2xl border border-white/5 rounded-3xl p-8 shadow-2xl">
                                <h2 className="text-xs font-black uppercase tracking-[0.3em] text-slate-500 mb-8 flex items-center gap-4">
                                    <span className="h-px w-8 bg-slate-800"></span>
                                    Site Logistics Heatmap
                                </h2>
                                <SiteLogisticsVisualization logistics={dashboardData?.logistics} />
                            </section>
                        </div>
                    )}

                    {activeTab === 'workforce' && (
                        <section className="bg-slate-900/40 backdrop-blur-2xl border border-white/5 rounded-3xl p-8 shadow-2xl animate-in fade-in slide-in-from-bottom-4 duration-700">
                            <h2 className="text-xs font-black uppercase tracking-[0.3em] text-slate-500 mb-8 flex items-center gap-4">
                                <span className="h-px w-8 bg-slate-800"></span>
                                Workforce Allocation & Optimization
                            </h2>
                            <LaborAllocationPanel contractors={dashboardData?.contractors} />
                        </section>
                    )}

                    {activeTab === 'zones' && (
                        <section className="bg-slate-900/40 backdrop-blur-2xl border border-white/5 rounded-3xl p-8 shadow-2xl animate-in fade-in slide-in-from-bottom-4 duration-700">
                            <h2 className="text-xs font-black uppercase tracking-[0.3em] text-slate-500 mb-8 flex items-center gap-4">
                                <span className="h-px w-8 bg-slate-800"></span>
                                Multi-Zone Execution Tracking
                            </h2>
                            <MultiZoneExecutionTracker zones={dashboardData?.progress?.zones_status} />
                        </section>
                    )}

                    {activeTab === 'risk' && (
                        <section className="bg-slate-900/40 backdrop-blur-2xl border border-white/5 rounded-3xl p-8 shadow-2xl animate-in fade-in slide-in-from-bottom-4 duration-700">
                            <h2 className="text-xs font-black uppercase tracking-[0.3em] text-slate-500 mb-8 flex items-center gap-4">
                                <span className="h-px w-8 bg-slate-800"></span>
                                Delay-Risk Intelligence
                            </h2>
                            <DelayRiskDashboard alerts={dashboardData?.progress?.active_delays} progress={dashboardData?.progress} />
                        </section>
                    )}

                    {activeTab === 'milestones' && (
                        <section className="bg-slate-900/40 backdrop-blur-2xl border border-white/5 rounded-3xl p-8 shadow-2xl animate-in fade-in slide-in-from-bottom-4 duration-700">
                            <h2 className="text-xs font-black uppercase tracking-[0.3em] text-slate-500 mb-8 flex items-center gap-4">
                                <span className="h-px w-8 bg-slate-800"></span>
                                Live Milestone Monitoring
                            </h2>
                            <LiveMilestoneMonitoringUI timeline={dashboardData?.timeline} />
                        </section>
                    )}

                    {activeTab === 'coordination' && (
                        <div className="space-y-8 animate-in fade-in slide-in-from-bottom-4 duration-700">
                            <section className="bg-slate-900/40 backdrop-blur-2xl border border-white/5 rounded-3xl p-8 shadow-2xl">
                                <h2 className="text-xs font-black uppercase tracking-[0.3em] text-slate-500 mb-8 flex items-center gap-4">
                                    <span className="h-px w-8 bg-slate-800"></span>
                                    Multi-Agent Coordination Overview
                                </h2>
                                <MultiAgentCoordinationDashboard data={coordinationData} />
                            </section>

                            <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
                                <section className="bg-slate-900/40 backdrop-blur-2xl border border-white/5 rounded-3xl p-8 shadow-2xl">
                                    <h2 className="text-xs font-black uppercase tracking-[0.3em] text-slate-500 mb-8 flex items-center gap-4">
                                        <span className="h-px w-8 bg-slate-800"></span>
                                        Cross-Agent Dependencies
                                    </h2>
                                    <CrossAgentDependencyViewer dependencies={coordinationData?.dependencies} />
                                </section>
                                <section className="bg-slate-900/40 backdrop-blur-2xl border border-white/5 rounded-3xl p-8 shadow-2xl">
                                    <ExecutionConsensusVisualization consensus={coordinationData?.consensus_pending} />
                                </section>
                            </div>

                            <section className="bg-slate-900/40 backdrop-blur-2xl border border-white/5 rounded-3xl p-8 shadow-2xl">
                                <h2 className="text-xs font-black uppercase tracking-[0.3em] text-slate-500 mb-8 flex items-center gap-4">
                                    <span className="h-px w-8 bg-slate-800"></span>
                                    Agent Synchronization Status
                                </h2>
                                <AgentSynchronizationPanel agents={coordinationData?.shared_context?.active_agents} />
                            </section>

                            <section className="bg-slate-900/40 backdrop-blur-2xl border border-white/5 rounded-3xl p-8 shadow-2xl min-h-[400px]">
                                <ConstructionOrchestrationConsole activity={coordinationData?.coordination_activity} />
                            </section>
                        </div>
                    )}

                    {activeTab === 'recovery' && (
                        <div className="max-w-2xl animate-in fade-in slide-in-from-bottom-4 duration-700">
                            <section className="bg-slate-900/40 backdrop-blur-2xl border border-white/5 rounded-3xl p-8 shadow-2xl">
                                <h2 className="text-xs font-black uppercase tracking-[0.3em] text-slate-500 mb-8 flex items-center gap-4">
                                    <span className="h-px w-8 bg-slate-800"></span>
                                    Recovery Intelligence
                                </h2>
                                <RecoveryPlanningPanel recoveryPlans={dashboardData?.recovery_plans} />
                            </section>
                        </div>
                    )}

                    {activeTab === 'traces' && (
                        <section className="bg-slate-900/40 backdrop-blur-2xl border border-white/5 rounded-3xl p-8 shadow-2xl animate-in fade-in slide-in-from-bottom-4 duration-700">
                            <h2 className="text-xs font-black uppercase tracking-[0.3em] text-slate-500 mb-8 flex items-center gap-4">
                                <span className="h-px w-8 bg-slate-800"></span>
                                AI Execution Traces
                            </h2>
                            <ExecutionTraceViewer traces={dashboardData?.traces} />
                        </section>
                    )}
                </div>

                {/* Side Feed Panel */}
                <div className="lg:col-span-1 space-y-8">
                    <section className="bg-slate-900/40 backdrop-blur-2xl border border-white/5 rounded-3xl p-6 shadow-2xl h-[450px] flex flex-col group">
                        <h2 className="text-xs font-black uppercase tracking-[0.3em] text-slate-500 mb-6 flex items-center gap-3">
                            <span className="w-2 h-2 bg-orange-500 rounded-full animate-pulse group-hover:animate-ping"></span>
                            Live Site Feed
                        </h2>
                        <LiveExecutionFeed events={events} />
                    </section>

                    <section className="bg-slate-900/40 backdrop-blur-2xl border border-blue-500/10 rounded-3xl p-6 shadow-2xl">
                        <h2 className="text-xs font-black uppercase tracking-[0.3em] text-blue-400/70 mb-6 flex items-center gap-3">
                            <span>✨</span>
                            AI Advisor
                        </h2>
                        <AIRecommendationPanel recommendations={dashboardData?.recommendations} />
                    </section>

                    <section className="bg-slate-900/40 backdrop-blur-2xl border border-red-500/10 rounded-3xl p-6 shadow-2xl">
                        <h2 className="text-xs font-black uppercase tracking-[0.3em] text-red-400/70 mb-6 flex items-center gap-3">
                            <span>🔔</span>
                            Critical Alerts
                        </h2>
                        <ConstructionAlertCenter alerts={dashboardData?.alerts} />
                    </section>
                </div>
            </div>
        </div>
    );
};

export default BuilderDashboard;
