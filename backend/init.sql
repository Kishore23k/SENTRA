#!/bin/bash

# Database initialization script for PostgreSQL
# Creates initial tables and indexes

psql -U ${POSTGRES_USER} -d ${POSTGRES_DB} <<EOF

-- Create UUID extension
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- Create departments table
CREATE TABLE IF NOT EXISTS departments (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    name VARCHAR(100) NOT NULL UNIQUE,
    manager_email VARCHAR(255),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- Create employees table
CREATE TABLE IF NOT EXISTS employees (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    email VARCHAR(255) NOT NULL UNIQUE,
    name VARCHAR(200),
    department_id UUID REFERENCES departments(id),
    role VARCHAR(100),
    hire_date TIMESTAMP WITH TIME ZONE,
    is_active BOOLEAN DEFAULT TRUE,
    current_health_score FLOAT DEFAULT 50.0,
    risk_level VARCHAR(20) DEFAULT 'low',
    last_survey_at TIMESTAMP WITH TIME ZONE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- Create survey responses table
CREATE TABLE IF NOT EXISTS survey_responses (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    employee_id UUID REFERENCES employees(id),
    form_id VARCHAR(100),
    response_id VARCHAR(100) NOT NULL UNIQUE,
    mongo_document_id VARCHAR(100),
    overall_sentiment VARCHAR(20),
    sentiment_score FLOAT,
    health_score FLOAT,
    joy FLOAT DEFAULT 0.0,
    sadness FLOAT DEFAULT 0.0,
    anger FLOAT DEFAULT 0.0,
    fear FLOAT DEFAULT 0.0,
    surprise FLOAT DEFAULT 0.0,
    disgust FLOAT DEFAULT 0.0,
    neutral FLOAT DEFAULT 0.0,
    key_themes JSONB DEFAULT '[]'::jsonb,
    risk_flags JSONB DEFAULT '[]'::jsonb,
    is_anonymous BOOLEAN DEFAULT TRUE,
    processed_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- Create alerts table
CREATE TABLE IF NOT EXISTS alerts (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    employee_id UUID REFERENCES employees(id),
    survey_response_id UUID REFERENCES survey_responses(id),
    department_id UUID REFERENCES departments(id),
    title VARCHAR(255) NOT NULL,
    description TEXT,
    risk_level VARCHAR(20) NOT NULL,
    is_resolved BOOLEAN DEFAULT FALSE,
    resolved_at TIMESTAMP WITH TIME ZONE,
    resolved_by VARCHAR(255),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- Create department metrics table
CREATE TABLE IF NOT EXISTS department_metrics (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    department_id UUID REFERENCES departments(id),
    period_start TIMESTAMP WITH TIME ZONE,
    period_end TIMESTAMP WITH TIME ZONE,
    avg_sentiment_score FLOAT,
    avg_health_score FLOAT,
    response_count INTEGER DEFAULT 0,
    at_risk_count INTEGER DEFAULT 0,
    top_themes JSONB DEFAULT '[]'::jsonb,
    emotion_breakdown JSONB DEFAULT '{}'::jsonb,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- Create indexes
CREATE INDEX IF NOT EXISTS idx_employees_department_id ON employees(department_id);
CREATE INDEX IF NOT EXISTS idx_employees_email ON employees(email);
CREATE INDEX IF NOT EXISTS idx_survey_responses_employee_id ON survey_responses(employee_id);
CREATE INDEX IF NOT EXISTS idx_survey_responses_response_id ON survey_responses(response_id);
CREATE INDEX IF NOT EXISTS idx_alerts_employee_id ON alerts(employee_id);
CREATE INDEX IF NOT EXISTS idx_alerts_department_id ON alerts(department_id);
CREATE INDEX IF NOT EXISTS idx_alerts_is_resolved ON alerts(is_resolved);

-- Create views
CREATE OR REPLACE VIEW employee_health_summary AS
SELECT
    e.id,
    e.email,
    e.name,
    e.current_health_score,
    e.risk_level,
    COUNT(sr.id) as survey_count,
    COUNT(a.id) FILTER (WHERE a.is_resolved = FALSE) as pending_alerts
FROM employees e
LEFT JOIN survey_responses sr ON e.id = sr.employee_id
LEFT JOIN alerts a ON e.id = a.employee_id
GROUP BY e.id;

CREATE OR REPLACE VIEW department_summary AS
SELECT
    d.id,
    d.name,
    COUNT(DISTINCT e.id) as employee_count,
    AVG(e.current_health_score) as avg_health_score,
    COUNT(DISTINCT e.id) FILTER (WHERE e.risk_level IN ('high', 'critical')) as at_risk_count
FROM departments d
LEFT JOIN employees e ON d.id = e.department_id
GROUP BY d.id;

EOF

echo "✅ Database initialized successfully"
