'use client';

import { useEffect, useState } from 'react';
import { PageWrapper } from '@/components/layout/PageWrapper';
import { Card } from '@/components/ui/Card';
import { Badge } from '@/components/ui/Badge';
import { Button } from '@/components/ui/Button';
import { employeesApi } from '@/lib/api';
import { getRiskColor } from '@/lib/utils';
import { Mail, Briefcase, Calendar } from 'lucide-react';

export default function EmployeesPage() {
  const [employees, setEmployees] = useState([]);
  const [loading, setLoading] = useState(true);
  const [filter, setFilter] = useState('all');

  useEffect(() => {
    const fetchEmployees = async () => {
      try {
        const response = await employeesApi.list();
        setEmployees(response.data);
      } catch (error) {
        console.error('Error fetching employees:', error);
      } finally {
        setLoading(false);
      }
    };

    fetchEmployees();
  }, []);

  const filtered = employees.filter(emp => {
    if (filter === 'at-risk') return emp.risk_level !== 'low';
    if (filter === 'critical') return emp.risk_level === 'critical';
    return true;
  });

  if (loading) return <PageWrapper title="Employees"><div>Loading...</div></PageWrapper>;

  return (
    <PageWrapper title="Employees">
      <div className="space-y-6">
        {/* Filters */}
        <div className="flex gap-2">
          <Button
            variant={filter === 'all' ? 'primary' : 'secondary'}
            onClick={() => setFilter('all')}
            size="sm"
          >
            All
          </Button>
          <Button
            variant={filter === 'at-risk' ? 'primary' : 'secondary'}
            onClick={() => setFilter('at-risk')}
            size="sm"
          >
            At Risk
          </Button>
          <Button
            variant={filter === 'critical' ? 'primary' : 'secondary'}
            onClick={() => setFilter('critical')}
            size="sm"
          >
            Critical
          </Button>
        </div>

        {/* Employees Grid */}
        <div className="grid gap-4">
          {filtered.length === 0 ? (
            <Card>
              <p className="text-gray-600">No employees found</p>
            </Card>
          ) : (
            filtered.map(employee => (
              <Card key={employee.id} className="p-6">
                <div className="flex items-start justify-between gap-4">
                  <div className="flex-1">
                    <h3 className="text-lg font-bold">{employee.name}</h3>
                    <div className="flex items-center gap-4 mt-2 text-sm text-gray-600">
                      <div className="flex items-center gap-1">
                        <Mail className="w-4 h-4" />
                        {employee.email}
                      </div>
                      {employee.role && (
                        <div className="flex items-center gap-1">
                          <Briefcase className="w-4 h-4" />
                          {employee.role}
                        </div>
                      )}
                      {employee.last_survey_at && (
                        <div className="flex items-center gap-1">
                          <Calendar className="w-4 h-4" />
                          Last survey: {new Date(employee.last_survey_at).toLocaleDateString()}
                        </div>
                      )}
                    </div>
                  </div>

                  <div className="text-right">
                    <p className={`text-3xl font-bold ${getRiskColor(employee.risk_level)}`}>
                      {employee.current_health_score.toFixed(1)}
                    </p>
                    <Badge text={employee.risk_level} type={employee.risk_level} />
                  </div>
                </div>
              </Card>
            ))
          )}
        </div>
      </div>
    </PageWrapper>
  );
}
