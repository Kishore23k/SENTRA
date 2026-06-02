import { SurveyResponse } from '@/types';
import { Card } from '../ui/Card';
import { formatDate } from '@/lib/utils';

interface FeedbackFeedProps {
  surveys: SurveyResponse[];
}

export function FeedbackFeed({ surveys }: FeedbackFeedProps) {
  return (
    <Card title="Recent Feedback">
      {surveys.length === 0 ? (
        <p className="text-gray-600">No feedback yet</p>
      ) : (
        <div className="space-y-3">
          {surveys.slice(0, 5).map(survey => (
            <div key={survey.id} className="p-3 bg-gray-50 rounded border-l-4 border-blue-500">
              <div className="flex justify-between items-start mb-1">
                <p className="font-semibold text-sm">Survey Response</p>
                <span className="text-xs text-gray-500">{formatDate(survey.processed_at)}</span>
              </div>
              <p className="text-xs text-gray-600 mb-2">
                Health Score: <strong>{survey.health_score.toFixed(1)}</strong>/100
              </p>
              <div className="flex gap-1 flex-wrap">
                {survey.risk_flags.slice(0, 2).map(flag => (
                  <span key={flag} className="text-xs bg-red-100 text-red-700 px-2 py-1 rounded">
                    {flag.replace('_', ' ')}
                  </span>
                ))}
              </div>
            </div>
          ))}
        </div>
      )}
    </Card>
  );
}
