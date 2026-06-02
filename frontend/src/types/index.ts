// Frontend types
export type SentimentLevel = 'very_positive' | 'positive' | 'neutral' | 'negative' | 'very_negative';
export type RiskLevel = 'low' | 'medium' | 'high' | 'critical';

export interface Employee {
  id: string;
  email: string;
  name: string;
  department_id: string;
  role?: string;
  current_health_score: number;
  risk_level: RiskLevel;
  last_survey_at?: string;
  created_at: string;
}

export interface SurveyResponse {
  id: string;
  employee_id?: string;
  form_id: string;
  response_id: string;
  overall_sentiment: SentimentLevel;
  sentiment_score: number;
  health_score: number;
  key_themes: string[];
  risk_flags: string[];
  processed_at: string;
}

export interface Alert {
  id: string;
  employee_id?: string;
  title: string;
  description?: string;
  risk_level: RiskLevel;
  is_resolved: boolean;
  created_at: string;
}

export interface Department {
  id: string;
  name: string;
  manager_email?: string;
  created_at: string;
}

export interface DashboardMetrics {
  total_employees: number;
  avg_health_score: number;
  at_risk_count: number;
  pending_alerts: number;
  sentiment_breakdown: {
    positive: number;
    neutral: number;
    negative: number;
  };
}

export interface EmotionData {
  joy: number;
  sadness: number;
  anger: number;
  fear: number;
  surprise: number;
  disgust: number;
  neutral: number;
}
