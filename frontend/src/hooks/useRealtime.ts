import { useEffect, useState } from 'react';

export function useRealtime<T>(
  fetchFunction: () => Promise<T>,
  interval: number = 30000
) {
  const [data, setData] = useState<T | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    const fetch = async () => {
      try {
        setLoading(true);
        const result = await fetchFunction();
        setData(result);
      } catch (err: any) {
        setError(err.message);
      } finally {
        setLoading(false);
      }
    };

    fetch();
    const timer = setInterval(fetch, interval);
    return () => clearInterval(timer);
  }, []);

  return { data, loading, error };
}
