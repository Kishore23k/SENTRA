import { useEffect, useState } from 'react';
import { employeesApi } from '@/lib/api';
import { Employee } from '@/types';

export function useEmployees(departmentId?: string) {
  const [employees, setEmployees] = useState<Employee[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    const fetchEmployees = async () => {
      try {
        setLoading(true);
        const response = await employeesApi.list(departmentId);
        setEmployees(response.data);
      } catch (err: any) {
        setError(err.message);
      } finally {
        setLoading(false);
      }
    };

    fetchEmployees();
  }, [departmentId]);

  return { employees, loading, error };
}
