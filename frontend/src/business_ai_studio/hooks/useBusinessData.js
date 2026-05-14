import { useState, useEffect, useCallback } from 'react';
import { businessStudioApi } from '../services/businessStudioApi';

export const useBusinessData = () => {
  const [marketing, setMarketing] = useState({ campaigns: [], analytics: {} });
  const [crm, setCrm] = useState({ pipeline: [], leads: [] });
  const [proposals, setProposals] = useState([]);
  const [executive, setExecutive] = useState({});
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  const fetchData = useCallback(async () => {
    setLoading(true);
    try {
      const [mktAn, mktCp, crmPl, crmLd, propList, execDb] = await Promise.all([
        businessStudioApi.getMarketingAnalytics(),
        businessStudioApi.getCampaigns(),
        businessStudioApi.getCRMPipeline(),
        businessStudioApi.getLeads(),
        businessStudioApi.getProposals(),
        businessStudioApi.getExecutiveDashboard()
      ]);

      setMarketing({ 
        analytics: mktAn.data || {}, 
        campaigns: mktCp.data?.campaigns || [] 
      });
      setCrm({ 
        pipeline: crmPl.data?.pipeline || [], 
        leads: crmLd.data?.leads || [] 
      });
      setProposals(propList.data?.proposals || []);
      setExecutive(execDb.data || {});
      setError(null);
    } catch (err) {
      console.error('Failed to fetch business data:', err);
      setError(err.message);
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    fetchData();
  }, [fetchData]);

  return { marketing, crm, proposals, executive, loading, error, refresh: fetchData };
};
