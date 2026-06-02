import { RiskLevel } from '@/types';
import { getRiskBgColor } from '@/lib/utils';

interface BadgeProps {
  text: string;
  type?: 'danger' | 'warning' | 'success' | 'info' | RiskLevel;
  className?: string;
}

export function Badge({ text, type = 'info', className = '' }: BadgeProps) {
  const typeClasses = {
    danger: 'badge-danger',
    warning: 'badge-warning',
    success: 'badge-success',
    info: 'badge-info',
    critical: 'badge-danger',
    high: 'badge-warning',
    medium: 'badge-warning',
    low: 'badge-success',
  };

  return (
    <span className={`badge ${typeClasses[type as keyof typeof typeClasses]} ${className}`}>
      {text}
    </span>
  );
}
