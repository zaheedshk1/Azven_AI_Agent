import { useState } from 'react';
import HistoryDashboard from './components/HistoryDashboard';
import InteractiveAIStudio from './ai_studio/pages/InteractiveAIStudio';
import ClientOnboardingDashboard from './client_ai_studio/dashboard/ClientOnboardingDashboard';
import InteractiveBuilderStudio from './builder_ai/pages/InteractiveBuilderStudio';
import BusinessStudioDashboard from './business_ai_studio/pages/BusinessStudioDashboard';

function App() {
  const [view, setView] = useState('validate'); // 'validate', 'history', 'studio', 'client', 'builder', or 'business'
  const [context, setContext] = useState({
    project_name: '',
    building_type: 'residential',
    jurisdiction: 'NBC',
    occupancy: ''
  });
  const [response, setResponse] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const handleChange = (e) => {
    const { name, value } = e.target;
    setContext((prev) => ({ ...prev, [name]: value }));
  };

  const handleCreateProject = async () => {
    setLoading(true);
    setError(null);
    setResponse(null);

    const payload = {
      context: {
        ...context,
        occupancy: context.occupancy ? parseInt(context.occupancy) : 0
      },
      items: ["corridor width 850mm"]
    };

    try {
      const res = await fetch('http://localhost:8000/project/validate', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(payload),
      });

      const data = await res.json();
      if (!res.ok || !data.success) {
        const msg = data.error?.message || data.detail || `Server error: ${res.status}`;
        throw new Error(msg);
      }

      setResponse(data.data);
    } catch (err) {
      setError(err.message === 'Failed to fetch' ? 'Backend API unavailable. Please check if the server is running.' : err.message);
      console.error('API Error:', err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div style={{ padding: '20px', fontFamily: 'sans-serif', maxWidth: '1200px', margin: '0 auto' }}>
      <div style={{ display: 'flex', gap: '10px', marginBottom: '30px', borderBottom: '2px solid #eee', paddingBottom: '10px', overflowX: 'auto' }}>
        <button 
          onClick={() => setView('validate')} 
          style={{ 
            padding: '10px 20px', 
            cursor: 'pointer', 
            backgroundColor: view === 'validate' ? '#007bff' : 'transparent',
            color: view === 'validate' ? 'white' : 'black',
            border: '1px solid #007bff',
            borderRadius: '4px',
            whiteSpace: 'nowrap'
          }}
        >
          New Validation
        </button>
        <button 
          onClick={() => setView('history')} 
          style={{ 
            padding: '10px 20px', 
            cursor: 'pointer', 
            backgroundColor: view === 'history' ? '#007bff' : 'transparent',
            color: view === 'history' ? 'white' : 'black',
            border: '1px solid #007bff',
            borderRadius: '4px',
            whiteSpace: 'nowrap'
          }}
        >
          History Dashboard
        </button>
        <button 
          onClick={() => setView('studio')} 
          style={{ 
            padding: '10px 20px', 
            cursor: 'pointer', 
            backgroundColor: view === 'studio' ? '#007bff' : 'transparent',
            color: view === 'studio' ? 'white' : 'black',
            border: '1px solid #007bff',
            borderRadius: '4px',
            whiteSpace: 'nowrap'
          }}
        >
          AI Design Studio
        </button>
        <button 
          onClick={() => setView('client')} 
          style={{ 
            padding: '10px 20px', 
            cursor: 'pointer', 
            backgroundColor: view === 'client' ? '#007bff' : 'transparent',
            color: view === 'client' ? 'white' : 'black',
            border: '1px solid #007bff',
            borderRadius: '4px',
            whiteSpace: 'nowrap'
          }}
        >
          Client AI Studio
        </button>
        <button 
          onClick={() => setView('builder')} 
          style={{ 
            padding: '10px 20px', 
            cursor: 'pointer', 
            backgroundColor: view === 'builder' ? '#007bff' : 'transparent',
            color: view === 'builder' ? 'white' : 'black',
            border: '1px solid #007bff',
            borderRadius: '4px',
            whiteSpace: 'nowrap'
          }}
        >
          Builder AI Studio
        </button>
        <button 
          onClick={() => setView('business')} 
          style={{ 
            padding: '10px 20px', 
            cursor: 'pointer', 
            backgroundColor: view === 'business' ? '#38bdf8' : 'transparent',
            color: view === 'business' ? 'white' : 'black',
            border: '1px solid #38bdf8',
            borderRadius: '4px',
            whiteSpace: 'nowrap',
            fontWeight: 'bold'
          }}
        >
          Business AI Studio
        </button>
      </div>

      {view === 'validate' ? (
        <div>
          {/* ... existing validation form ... */}
          <h1>Project Context</h1>
          
          <div style={{ marginBottom: '10px' }}>
            <label>Project Name: </label>
            <input
              type="text"
              name="project_name"
              value={context.project_name}
              onChange={handleChange}
            />
          </div>

          <div style={{ marginBottom: '10px' }}>
            <label>Building Type: </label>
            <select name="building_type" value={context.building_type} onChange={handleChange}>
              <option value="residential">Residential</option>
              <option value="commercial">Commercial</option>
            </select>
          </div>

          <div style={{ marginBottom: '10px' }}>
            <label>Jurisdiction: </label>
            <select name="jurisdiction" value={context.jurisdiction} onChange={handleChange}>
              <option value="NBC">NBC</option>
              <option value="UDCPR">UDCPR</option>
              <option value="LOCAL">LOCAL</option>
            </select>
          </div>

          <div style={{ marginBottom: '10px' }}>
            <label>Occupancy: </label>
            <input
              type="number"
              name="occupancy"
              value={context.occupancy}
              onChange={handleChange}
            />
          </div>

          <button 
            onClick={handleCreateProject}
            disabled={loading}
            style={{ padding: '10px 20px', cursor: loading ? 'not-allowed' : 'pointer' }}
          >
            {loading ? 'Processing...' : 'Create Project'}
          </button>

          {error && (
            <div style={{ marginTop: '20px', color: 'red', padding: '10px', border: '1px solid red', borderRadius: '4px' }}>
              <strong>Error:</strong> {error}
            </div>
          )}

          {response && (
            <div style={{ marginTop: '20px', padding: '10px', border: '1px solid #ccc', borderRadius: '4px', backgroundColor: '#f9f9f9' }}>
              <h2 style={{ color: 'green' }}>Project Created Successfully!</h2>
              <h3>Results for: {response.project_name}</h3>
              {response.results.map((result, index) => (
                <div key={index} style={{ marginBottom: '15px', padding: '10px', borderBottom: '1px solid #ddd' }}>
                  <div><strong>Verdict:</strong> <span style={{ color: result.verdict === 'PASS' ? 'green' : 'red' }}>{result.verdict}</span></div>
                  <div><strong>Explanation:</strong> {result.explanation}</div>
                  <div><strong>Recommendation:</strong> {result.recommendation}</div>
                  {result.citations && result.citations.length > 0 && (
                    <div><strong>Citations:</strong> {result.citations.join(', ')}</div>
                  )}
                </div>
              ))}
            </div>
          )}
        </div>
      ) : view === 'history' ? (
        <HistoryDashboard />
      ) : view === 'studio' ? (
        <InteractiveAIStudio />
      ) : view === 'client' ? (
        <ClientOnboardingDashboard />
      ) : view === 'builder' ? (
        <InteractiveBuilderStudio />
      ) : (
        <BusinessStudioDashboard />
      )}
    </div>
  );
}

export default App;
