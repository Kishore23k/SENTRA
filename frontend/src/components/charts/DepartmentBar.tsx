import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts';

interface DepartmentData {
  name: string;
  employees: number;
  health_score: number;
  surveys: number;
}

interface DepartmentBarProps {
  data: DepartmentData[];
}

export function DepartmentBar({ data }: DepartmentBarProps) {
  return (
    <div className="card">
      <h3 className="font-bold mb-4">Department Metrics</h3>
      <ResponsiveContainer width="100%" height={300}>
        <BarChart data={data}>
          <CartesianGrid strokeDasharray="3 3" />
          <XAxis dataKey="name" />
          <YAxis />
          <Tooltip />
          <Legend />
          <Bar dataKey="health_score" fill="#0ea5e9" name="Avg Health Score" />
          <Bar dataKey="employees" fill="#10b981" name="Employees" />
          <Bar dataKey="surveys" fill="#fbbf24" name="Survey Count" />
        </BarChart>
      </ResponsiveContainer>
    </div>
  );
}
