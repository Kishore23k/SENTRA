import { AlertTriangle } from 'lucide-react';
import { Card } from '../ui/Card';

interface RiskData {
  critical: number;
  high: number;
  medium: number;
}

interface RiskIndicatorProps {
  data: RiskData;
}

export function RiskIndicator({ data }: RiskIndicatorProps) {
  const total = data.critical + data.high + data.medium;

  return (
    <Card className="text-center">
      <div className="flex items-center justify-center mb-4">
        <AlertTriangle className="w-8 h-8 text-red-600" />
      </div>
      <h3 className="font-bold text-lg mb-4">At-Risk Overview</h3>
      <div className="grid grid-cols-3 gap-4">
        <div>
          <p className="text-2xl font-bold text-red-600">{data.critical}</p>
          <p className="text-xs text-gray-600">Critical</p>
        </div>
        <div>
          <p className="text-2xl font-bold text-orange-600">{data.high}</p>
          <p className="text-xs text-gray-600">High</p>
        </div>
        <div>
          <p className="text-2xl font-bold text-yellow-600">{data.medium}</p>
          <p className="text-xs text-gray-600">Medium</p>
        </div>
      </div>
      <p className="text-sm text-gray-600 mt-4">Total: {total} employees</p>
    </Card>
  );
}
