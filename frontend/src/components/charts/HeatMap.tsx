import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts';

interface HeatMapData {
  department: string;
  health_score: number;
  sentiment: number;
  at_risk: number;
}

interface HeatMapProps {
  data: HeatMapData[];
}

export function HeatMap({ data }: HeatMapProps) {
  return (
    <div className="card">
      <h3 className="font-bold mb-4">Department Health Heatmap</h3>
      <ResponsiveContainer width="100%" height={300}>
        <BarChart data={data}>
          <CartesianGrid strokeDasharray="3 3" />
          <XAxis dataKey="department" />
          <YAxis />
          <Tooltip />
          <Legend />
          <Bar dataKey="health_score" fill="#10b981" name="Health Score" />
          <Bar dataKey="sentiment" fill="#0ea5e9" name="Sentiment" />
          <Bar dataKey="at_risk" fill="#ef4444" name="At Risk" />
        </BarChart>
      </ResponsiveContainer>
    </div>
  );
}
