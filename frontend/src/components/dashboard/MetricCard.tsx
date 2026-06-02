import { Card } from '../ui/Card';
import { Badge } from '../ui/Badge';
import { RiskLevel } from '@/types';

interface MetricCardProps {
  title: string;
  value: number | string;
  subtitle?: string;
  icon?: React.ReactNode;
  trend?: number;
  riskLevel?: RiskLevel;
}

export function MetricCard({
  title,
  value,
  subtitle,
  icon,
  trend,
  riskLevel,
}: MetricCardProps) {
  return (
    <Card className="flex items-center gap-4">
      {icon && <div className="text-3xl">{icon}</div>}
      <div className="flex-1">
        <p className="text-gray-600 text-sm">{title}</p>
        <p className="text-2xl font-bold">{value}</p>
        {subtitle && <p className="text-xs text-gray-500">{subtitle}</p>}
        {trend && (
          <p className={`text-sm ${trend > 0 ? 'text-green-600' : 'text-red-600'}`}>
            {trend > 0 ? '↑' : '↓'} {Math.abs(trend)}%
          </p>
        )}
        {riskLevel && <Badge text={riskLevel} type={riskLevel} />}
      </div>
    </Card>
  );
}
