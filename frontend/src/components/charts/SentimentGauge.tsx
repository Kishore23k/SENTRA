import { PieChart, Pie, Cell, ResponsiveContainer, Legend, Tooltip } from 'recharts';

interface SentimentGaugeProps {
  score: number;
  label?: string;
}

export function SentimentGauge({ score, label = 'Sentiment' }: SentimentGaugeProps) {
  const data = [
    { name: 'Positive', value: Math.max(0, score * 100) },
    { name: 'Negative', value: Math.max(0, -score * 100) },
    { name: 'Neutral', value: Math.max(0, 100 - Math.abs(score * 100)) },
  ].filter(d => d.value > 0);

  const colors = ['#10b981', '#ef4444', '#9ca3af'];

  return (
    <div className="card">
      <h3 className="font-bold mb-4">{label}</h3>
      <ResponsiveContainer width="100%" height={200}>
        <PieChart>
          <Pie
            data={data}
            cx="50%"
            cy="50%"
            innerRadius={60}
            outerRadius={90}
            paddingAngle={2}
            dataKey="value"
          >
            {data.map((entry, index) => (
              <Cell key={`cell-${index}`} fill={colors[index]} />
            ))}
          </Pie>
          <Tooltip />
          <Legend />
        </PieChart>
      </ResponsiveContainer>
      <p className="text-center mt-4 text-2xl font-bold">
        {(score * 100).toFixed(1)}%
      </p>
    </div>
  );
}
