import { Alert } from '@/types';
import { Card } from '../ui/Card';
import { Badge } from '../ui/Badge';
import { AlertCircle } from 'lucide-react';

interface AlertPanelProps {
  alerts: Alert[];
  onResolve?: (alertId: string) => void;
}

export function AlertPanel({ alerts, onResolve }: AlertPanelProps) {
  const pendingAlerts = alerts.filter(a => !a.is_resolved);

  return (
    <Card title="Recent Alerts">
      {pendingAlerts.length === 0 ? (
        <p className="text-gray-600">No pending alerts</p>
      ) : (
        <div className="space-y-3">
          {pendingAlerts.slice(0, 5).map(alert => (
            <div key={alert.id} className="flex items-start gap-3 p-3 bg-gray-50 rounded">
              <AlertCircle className="w-5 h-5 text-red-600 flex-shrink-0 mt-1" />
              <div className="flex-1">
                <p className="font-semibold text-sm">{alert.title}</p>
                <p className="text-xs text-gray-600">{alert.description}</p>
                <Badge text={alert.risk_level} type={alert.risk_level} />
              </div>
            </div>
          ))}
        </div>
      )}
    </Card>
  );
}
