'use client';

import { useEffect, useState } from 'react';
import { PageWrapper } from '@/components/layout/PageWrapper';
import { MetricCard } from '@/components/dashboard/MetricCard';
import { AlertPanel } from '@/components/dashboard/AlertPanel';
import { FeedbackFeed } from '@/components/dashboard/FeedbackFeed';
import { RiskIndicator } from '@/components/dashboard/RiskIndicator';
import { SentimentGauge } from '@/components/charts/SentimentGauge';
import { TrendLine } from '@/components/charts/TrendLine';
import { BarChart3, Users, TrendingUp, AlertCircle } from 'lucide-react';
import { alertsApi, surveysApi, employeesApi } from '@/lib/api';

export default function Dashboard() {
  const [loading, setLoading] = useState(true);
  const [alerts, setAlerts] = useState([]);
  const [surveys, setSurveys] = useState([]);
  const [employees, setEmployees] = useState([]);
  const [metrics, setMetrics] = useState({
    total_employees: 0,
    avg_health_score: 0,
    at_risk_count: 0,
    pending_alerts: 0,
  });

  useEffect(() => {
    const fetchData = async () => {
      try {
        const [alertsRes, surveysRes, employeesRes] = await Promise.all([
          alertsApi.list(undefined, false),
          surveysApi.list(undefined, 7),
          employeesApi.list(),
        ]);

        setAlerts(alertsRes.data);
        setSurveys(surveysRes.data);
        setEmployees(employeesRes.data);

        // Calculate metrics
        const avgHealth =
          employeesRes.data.reduce((sum: number, emp: any) => sum + emp.current_health_score, 0) /
          employeesRes.data.length || 0;
        const atRisk = employeesRes.data.filter((emp: any) => emp.risk_level !== 'low').length;

        setMetrics({
          total_employees: employeesRes.data.length,
          avg_health_score: avgHealth,
          at_risk_count: atRisk,
          pending_alerts: alertsRes.data.filter((a: any) => !a.is_resolved).length,
        });
      } catch (error) {
        console.error('Error fetching dashboard data:', error);
      } finally {
        setLoading(false);
      }
    };

    fetchData();
    const interval = setInterval(fetchData, 30000); // Refresh every 30 seconds
    return () => clearInterval(interval);
  }, []);

  if (loading) {
    return <PageWrapper title="Dashboard"><div>Loading...</div></PageWrapper>;
  }

  return (
    <PageWrapper title="Dashboard">
      <div className="space-y-6">
        {/* Metrics Grid */}
        <div className="grid md:grid-cols-2 lg:grid-cols-4 gap-4">
          <MetricCard
            title="Total Employees"
            value={metrics.total_employees}
            icon={<Users className="w-6 h-6 text-blue-600" />}
          />
          <MetricCard
            title="Avg Health Score"
            value={metrics.avg_health_score.toFixed(1)}
            subtitle="/ 100"
            icon={<TrendingUp className="w-6 h-6 text-green-600" />}
            riskLevel={
              metrics.avg_health_score >= 75 ? 'low'
              : metrics.avg_health_score >= 50 ? 'medium'
              : metrics.avg_health_score >= 25 ? 'high'
              : 'critical'
            }
          />
          <MetricCard
            title="At Risk"
            value={metrics.at_risk_count}
            subtitle={`${((metrics.at_risk_count / metrics.total_employees) * 100).toFixed(1)}%`}
            icon={<AlertCircle className="w-6 h-6 text-red-600" />}
          />
          <MetricCard
            title="Pending Alerts"
            value={metrics.pending_alerts}
            icon={<BarChart3 className="w-6 h-6 text-orange-600" />}
          />
        </div>

        {/* Charts Grid */}
        <div className="grid md:grid-cols-2 gap-6">
          <SentimentGauge score={0.65} label="Overall Sentiment" />
          <RiskIndicator data={{ critical: 2, high: 5, medium: 8 }} />
        </div>

        {/* Panels Grid */}
        <div className="grid md:grid-cols-2 gap-6">
          <AlertPanel alerts={alerts} />
          <FeedbackFeed surveys={surveys} />
        </div>

        {/* Trends */}
        <TrendLine
          data={[
            { date: '2024-01-01', score: 65 },
            { date: '2024-01-02', score: 68 },
            { date: '2024-01-03', score: 72 },
            { date: '2024-01-04', score: 70 },
            { date: '2024-01-05', score: 75 },
          ]}
          title="7-Day Health Score Trend"
        />
      </div>
    </PageWrapper>
  );
}
