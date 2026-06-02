'use client';

import { PageWrapper } from '@/components/layout/PageWrapper';
import { Card } from '@/components/ui/Card';
import { TrendLine } from '@/components/charts/TrendLine';
import { HeatMap } from '@/components/charts/HeatMap';
import { DepartmentBar } from '@/components/charts/DepartmentBar';

export default function AnalyticsPage() {
  const trendData = [
    { date: 'Week 1', score: 68 },
    { date: 'Week 2', score: 71 },
    { date: 'Week 3', score: 69 },
    { date: 'Week 4', score: 75 },
  ];

  const heatmapData = [
    { department: 'Engineering', health_score: 75, sentiment: 0.65, at_risk: 2 },
    { department: 'Sales', health_score: 68, sentiment: 0.55, at_risk: 5 },
    { department: 'HR', health_score: 82, sentiment: 0.75, at_risk: 1 },
    { department: 'Operations', health_score: 70, sentiment: 0.60, at_risk: 3 },
  ];

  const departmentData = [
    { name: 'Engineering', employees: 25, health_score: 75, surveys: 18 },
    { name: 'Sales', employees: 30, health_score: 68, surveys: 22 },
    { name: 'HR', employees: 10, health_score: 82, surveys: 8 },
    { name: 'Operations', employees: 15, health_score: 70, surveys: 12 },
  ];

  return (
    <PageWrapper title="Analytics">
      <div className="space-y-6">
        <TrendLine data={trendData} title="Monthly Health Score Trend" />
        <HeatMap data={heatmapData} />
        <DepartmentBar data={departmentData} />

        <Card title="Key Insights">
          <div className="space-y-4">
            <div className="p-3 bg-green-50 border-l-4 border-green-500">
              <p className="font-semibold text-sm text-green-900">
                ✅ HR Department Leading Performance
              </p>
              <p className="text-xs text-green-700 mt-1">
                HR team maintains highest health scores at 82/100
              </p>
            </div>
            <div className="p-3 bg-yellow-50 border-l-4 border-yellow-500">
              <p className="font-semibold text-sm text-yellow-900">
                ⚠️ Sales Team Needs Attention
              </p>
              <p className="text-xs text-yellow-700 mt-1">
                Sales has 5 at-risk employees and lowest sentiment scores
              </p>
            </div>
            <div className="p-3 bg-blue-50 border-l-4 border-blue-500">
              <p className="font-semibold text-sm text-blue-900">
                📈 Positive Trend Overall
              </p>
              <p className="text-xs text-blue-700 mt-1">
                Company health score improved 7 points over the past month
              </p>
            </div>
          </div>
        </Card>
      </div>
    </PageWrapper>
  );
}
