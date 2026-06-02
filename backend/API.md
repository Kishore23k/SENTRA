# SENTRA Backend API

Fast, production-ready API endpoints for employee health tracking.

## Available Endpoints

### Health & Info
- `GET /` - Root endpoint
- `GET /health` - Health check
- `GET /config` - App configuration

### Employees
- `GET /employees` - List all employees
- `POST /employees` - Create employee
- `GET /employees/{id}` - Get employee details
- `PATCH /employees/{id}` - Update employee
- `DELETE /employees/{id}` - Deactivate employee
- `GET /employees/{id}/health` - Get employee health metrics

### Surveys
- `GET /surveys` - List surveys
- `GET /surveys/{id}` - Get survey details
- `GET /surveys/employee/{id}/recent` - Get employee's recent surveys
- `GET /surveys/stats/department/{id}` - Get department survey stats

### Alerts
- `GET /alerts` - List alerts
- `GET /alerts/{id}` - Get alert details
- `PATCH /alerts/{id}/resolve` - Resolve alert
- `GET /alerts/department/{id}/summary` - Get department alert summary
- `GET /alerts/at-risk/employees` - List at-risk employees

### Webhooks
- `POST /webhooks/typeform` - Typeform webhook receiver
- `POST /webhooks/survey/process` - Process survey manually
- `GET /webhooks/task/{id}` - Get async task status

## Running Tests

```bash
pytest
```

## Authentication

All endpoints support JWT authentication. Include token in Authorization header:
```
Authorization: Bearer <token>
```
