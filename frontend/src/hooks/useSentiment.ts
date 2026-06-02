import { useEffect, useState } from 'react';
import { surveysApi } from '@/lib/api';
import { SurveyResponse } from '@/types';

export function useSentiment(employeeId?: string) {
  const [surveys, setSurveys] = useState<SurveyResponse[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    const fetchSurveys = async () => {
      try {
        setLoading(true);
        const response = await surveysApi.list(employeeId);
        setSurveys(response.data);
      } catch (err: any) {
        setError(err.message);
      } finally {
        setLoading(false);
      }
    };

    fetchSurveys();
  }, [employeeId]);

  return { surveys, loading, error };
}
