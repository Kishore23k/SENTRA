'use client';

import { useEffect, useState } from 'react';
import { PageWrapper } from '@/components/layout/PageWrapper';
import { Card } from '@/components/ui/Card';
import { Badge } from '@/components/ui/Badge';
import { surveysApi } from '@/lib/api';
import { formatDate } from '@/lib/utils';

export default function SurveysPage() {
  const [surveys, setSurveys] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchSurveys = async () => {
      try {
        const response = await surveysApi.list(undefined, 30);
        setSurveys(response.data);
      } catch (error) {
        console.error('Error fetching surveys:', error);
      } finally {
        setLoading(false);
      }
    };

    fetchSurveys();
  }, []);

  if (loading) return <PageWrapper title="Surveys"><div>Loading...</div></PageWrapper>;

  return (
    <PageWrapper title="Recent Surveys">
      <div className="space-y-4">
        {surveys.length === 0 ? (
          <Card><p className="text-gray-600">No surveys found</p></Card>
        ) : (
          surveys.map(survey => (
            <Card key={survey.id} className="p-6">
              <div className="flex items-start justify-between">
                <div className="flex-1">
                  <p className="text-sm text-gray-500">Survey ID: {survey.response_id}</p>
                  <p className="text-lg font-semibold mt-2">
                    Health Score: <span className="text-blue-600">{survey.health_score.toFixed(1)}</span>/100
                  </p>
                  <p className="text-sm text-gray-600 mt-1">
                    Sentiment: <strong>{survey.overall_sentiment.replace('_', ' ')}</strong>
                  </p>

                  {survey.risk_flags.length > 0 && (
                    <div className="mt-3 flex gap-2 flex-wrap">
                      {survey.risk_flags.map(flag => (
                        <Badge key={flag} text={flag} type="warning" />
                      ))}
                    </div>
                  )}

                  {survey.key_themes.length > 0 && (
                    <div className="mt-3">
                      <p className="text-xs font-semibold text-gray-600">Themes:</p>
                      <div className="flex gap-2 mt-1 flex-wrap">
                        {survey.key_themes.map(theme => (
                          <span key={theme} className="text-xs bg-blue-100 text-blue-700 px-2 py-1 rounded">
                            {theme}
                          </span>
                        ))}
                      </div>
                    </div>
                  )}
                </div>

                <div className="text-right text-sm text-gray-600">
                  {formatDate(survey.processed_at)}
                </div>
              </div>
            </Card>
          ))
        )}
      </div>
    </PageWrapper>
  );
}
