import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts';
import { EmotionData } from '@/types';

interface EmotionRadarProps {
  emotions: EmotionData;
}

export function EmotionRadar({ emotions }: EmotionRadarProps) {
  const data = [
    { emotion: 'Joy', value: emotions.joy * 100 },
    { emotion: 'Sadness', value: emotions.sadness * 100 },
    { emotion: 'Anger', value: emotions.anger * 100 },
    { emotion: 'Fear', value: emotions.fear * 100 },
    { emotion: 'Surprise', value: emotions.surprise * 100 },
    { emotion: 'Disgust', value: emotions.disgust * 100 },
  ];

  const colors = {
    'Joy': '#fbbf24',
    'Sadness': '#3b82f6',
    'Anger': '#ef4444',
    'Fear': '#8b5cf6',
    'Surprise': '#06b6d4',
    'Disgust': '#10b981',
  };

  return (
    <div className="card">
      <h3 className="font-bold mb-4">Emotion Breakdown</h3>
      <ResponsiveContainer width="100%" height={300}>
        <BarChart data={data}>
          <CartesianGrid strokeDasharray="3 3" />
          <XAxis dataKey="emotion" />
          <YAxis label={{ value: 'Confidence (%)', angle: -90, position: 'insideLeft' }} />
          <Tooltip />
          <Bar dataKey="value" fill="#8884d8" />
        </BarChart>
      </ResponsiveContainer>
    </div>
  );
}
